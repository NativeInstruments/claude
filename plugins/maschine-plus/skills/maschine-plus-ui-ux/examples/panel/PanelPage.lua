------------------------------------------------------------------------------------------------------------------------
-- PANEL page: the front panel of the focused plug-in over both displays, below the head row.
--
-- A plug-in has a panel when PanelPage.txt lists it: Bar#PanelTable carries one property "panel-<key>" per panel,
-- where <key> is the plug-in's name in lower case without anything but letters and digits. The stylesheet also
-- names the pictures by that key (attribute "panel"), so a new panel needs pictures and stylesheet rules only.
--
-- The page draws three things: a background picture per display, one picture strip of FRAMES frames per knob (the
-- frame follows the parameter's normalised value) and the value text of each parameter. The eight parameters are
-- those of the plug-in page; Maschine itself turns them from the encoders (ENC_MODE_CONTROL), as on that page.
--
-- The plug-in page opens this page from its PANEL button (ControlPageMK3). The page closes itself when the focus
-- moves to a slot without a panel.
--
-- The controller registers the page on a borrowed page id, one that exists in Maschine and that no page of the
-- Maschine+ uses, and stores it in PanelPage.PageID (make_overlay.py writes that patch).
------------------------------------------------------------------------------------------------------------------------

require "Scripts/Shared/Pages/PageMaschine"
require "Scripts/Shared/Components/ScreenMaschine"
require "Scripts/Shared/Helpers/MaschineHelper"

local class = require 'Scripts/Shared/Helpers/classy'
PanelPage = class( 'PanelPage', PageMaschine )

-- Set by the controller once the page is registered. Without it no PANEL button shows.
PanelPage.PageID = nil

-- Geometry, as in PanelPage.txt and the background pictures. Positions are in the coordinates of one display.
local HEAD_HEIGHT = 35
local COLUMN_WIDTH = 120        -- one encoder
local KNOB_SIZE = 66            -- one frame of a knob strip
local KNOB_Y = 124              -- knob centre, below the head row
local VALUE_WIDTH = 80
local VALUE_Y = 192             -- top of the value window, below the head row
local FRAMES = 64

local BUTTON_INDEX_BACK = 1
local POLL_TICKS = 2            -- the controller timer runs at 50 ticks a second

local ATTR_PANEL = NI.UTILS.Symbol("panel")
local ATTR_FRAME = NI.UTILS.Symbol("frame")

local Table = nil               -- the widget that carries the panel-<key> properties
local Known = {}                -- key -> whether the stylesheet lists it

------------------------------------------------------------------------------------------------------------------------

-- The key of the panel of the focus slot's plug-in, or nil: no slot, an internal module, a plug-in without a panel.
function PanelPage.getFocusPanel()

    if not Table or not PanelPage.PageID then
        return nil
    end

    local Slot = NI.DATA.StateHelper.getFocusSlot(App)
    local Module = Slot and Slot:getModule()
    local Info = Module and Module:getInfo()
    if not Info or Info:getId() ~= NI.DATA.ModuleInfo.ID_PLUGINHOST then
        return nil
    end

    local Name = NI.DATA.SlotAlgorithms.getDisplayName(Slot)
    local Key = string.gsub(string.lower(Name or ""), "[^%l%d]", "")
    if not string.match(Key, "^%l") then
        return nil -- attribute values must be identifiers
    end

    if Known[Key] == nil then
        Known[Key] = Table:getStringProperty("panel-"..Key, "no") ~= "no"
    end

    return Known[Key] and Key or nil

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage.open()

    if PanelPage.PageID and PanelPage.getFocusPanel() then
        NHLController:getPageStack():pushPage(PanelPage.PageID)
    end

end

------------------------------------------------------------------------------------------------------------------------
-- The page
------------------------------------------------------------------------------------------------------------------------

function PanelPage:__init(Controller)

    PageMaschine.__init(self, "PanelPage", Controller)

    self.PageLEDs = { NI.HW.LED_CONTROL }

    self.Panel = nil    -- the key of the panel that shows
    self.Frames = {}    -- per knob, what the widgets show now
    self.Texts = {}
    self.Ticks = 0

    self:setupScreen()

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:setupScreen()

    self.Screen = ScreenMaschine(self)
    self.Screen:addScreenButtonBar(self.Screen.ScreenLeft, {"BACK", "", "", ""}, "HeadButton")
    self.Screen:addScreenButtonBar(self.Screen.ScreenRight, {"", "", "", ""}, "HeadButton")

    self.Backgrounds = {}
    self.Knobs = {}
    self.Values = {}

    -- inserted in drawing order: background, then knobs, then texts
    for Side, Screen in ipairs({ self.Screen.ScreenLeft, self.Screen.ScreenRight }) do

        self.Backgrounds[Side] = NI.GUI.insertLabel(Screen, Side == 1 and "PanelBackgroundLeft" or "PanelBackgroundRight")
        self.Backgrounds[Side]:style("", "PanelBackground")
        self.Backgrounds[Side]:setNoAlign(true)

        for Column = 1, 4 do
            local Index = (Side - 1) * 4 + Column
            self.Knobs[Index] = NI.GUI.insertLabel(Screen, "PanelKnob"..Index)
            self.Knobs[Index]:style("", "PanelKnob")
            self.Knobs[Index]:setNoAlign(true)
        end

        for Column = 1, 4 do
            local Index = (Side - 1) * 4 + Column
            self.Values[Index] = NI.GUI.insertLabel(Screen, "PanelValue"..Index)
            self.Values[Index]:style("", "PanelValue")
            self.Values[Index]:setNoAlign(true)
        end

    end

    Table = NI.GUI.insertBar(self.Screen.ScreenLeft, "PanelTable")
    Table:style(NI.GUI.ALIGN_WIDGET_DOWN, "")
    Table:setNoAlign(true)
    Table:setVisible(false)

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:placeWidgets()

    for Side = 1, 2 do
        self.Backgrounds[Side]:setPos(0, HEAD_HEIGHT)
    end

    for Index = 1, 8 do
        local X = COLUMN_WIDTH * ((Index - 1) % 4) + COLUMN_WIDTH / 2
        self.Knobs[Index]:setPos(X - KNOB_SIZE / 2, HEAD_HEIGHT + KNOB_Y - KNOB_SIZE / 2)
        self.Values[Index]:setPos(X - VALUE_WIDTH / 2, HEAD_HEIGHT + VALUE_Y)
    end

end

------------------------------------------------------------------------------------------------------------------------

-- Runs Function unless an earlier call failed: an error must not repeat on every timer tick
function PanelPage:guarded(Function)

    if self.Failed then
        return
    end

    local Ok, Error = pcall(Function)
    if not Ok then
        self.Failed = true
        print("PanelPage stopped: "..tostring(Error))
    end

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:setPanel(Key)

    if Key == self.Panel or not Key then
        return
    end

    self.Panel = Key
    self.Frames = {}
    self.Texts = {}

    for Side = 1, 2 do
        self.Backgrounds[Side]:setAttribute(ATTR_PANEL, Key)
    end
    for Index = 1, 8 do
        self.Knobs[Index]:setAttribute(ATTR_PANEL, Key)
        self.Values[Index]:setAttribute(ATTR_PANEL, Key)
    end

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:onShow(Show)

    if Show then

        self.Failed = false
        self:guarded(function()
            self:placeWidgets()
            self:setPanel(PanelPage.getFocusPanel())
        end)
        NHLController:setEncoderMode(NI.HW.ENC_MODE_CONTROL)
        -- Maschine gives a page id it has no pad mode for no pads at all: play the sounds as on the plug-in page.
        -- Maschine turns this into Keyboard or 16 Velocity mode when one of them is on. The base class restores
        -- the page default when the page hides.
        if NI.HW.FEATURE.PADS then
            NHLController:setPadMode(NI.HW.PAD_MODE_SOUND)
        end

    else

        NHLController:setEncoderMode(NI.HW.ENC_MODE_NONE)

    end

    PageMaschine.onShow(self, Show)

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:updateScreenButtons(ForceUpdate)

    -- not the base class: on a modifier page id it makes button 1 the pin button
    self.Screen.ScreenButton[BUTTON_INDEX_BACK]:setSelected(false)
    self.Controller:updateScreenButtonLEDs(self.Screen.ScreenButton)

end

------------------------------------------------------------------------------------------------------------------------

-- The eight parameters of the focus slot's page, as the plug-in page collects them
function PanelPage:updateParameters(ForceUpdate)

    local Params = {}
    for Index = 1, 8 do
        Params[Index] = NI.DATA.ParameterCache.getParameterByPosition(App, Index - 1)
    end

    self.ParameterHandler.NumPages = NI.DATA.ParameterCache.getNumPages(App)
    self.ParameterHandler.PageIndex = NI.DATA.ParameterCache.getFocusPage(App) + 1
    self.ParameterHandler:setParameters(Params, true)
    self.Controller.CapacitiveList:assignParametersToCaps(Params)

    self:guarded(function() self:updateKnobs() end)

    PageMaschine.updateParameters(self, ForceUpdate)

end

------------------------------------------------------------------------------------------------------------------------

-- Knob frames and value texts from the parameters; touches a widget only when what it shows changes
function PanelPage:updateKnobs()

    for Index = 1, 8 do

        local Param = self.ParameterHandler.Parameters[Index]
        local Frame = 0
        local Text = ""

        if Param then
            local Value = MaschineHelper.getModulatedValueNormalized(Param) or 0
            Frame = math.floor(math.max(0, math.min(1, Value)) * (FRAMES - 1) + 0.5)
            Text = NI.GUI.ParameterWidgetHelper.getValueString(Param, MaschineHelper.isAutoWriting())
        end

        if Frame ~= self.Frames[Index] then
            self.Frames[Index] = Frame
            self.Knobs[Index]:setAttribute(ATTR_FRAME, "f"..Frame)
        end

        if Text ~= self.Texts[Index] then
            self.Texts[Index] = Text
            self.Values[Index]:setText(Text)
        end

    end

end

------------------------------------------------------------------------------------------------------------------------

-- Follows the focus and values that change without a model update (automation, modulation)
function PanelPage:onControllerTimer()

    self.Ticks = self.Ticks + 1
    if self.Ticks % POLL_TICKS ~= 0 then
        return
    end

    self:guarded(function()

        local Key = PanelPage.getFocusPanel()

        if not Key or not MaschineHelper:isShowingPlugins() then
            if NHLController:getPageStack():getTopPage() == PanelPage.PageID then
                NHLController:getPageStack():popPage()
            end
            return
        end

        self:setPanel(Key)

        for Index = 1, 8 do
            self.ParameterHandler.Parameters[Index] = NI.DATA.ParameterCache.getParameterByPosition(App, Index - 1)
        end
        self:updateKnobs()

    end)

end

------------------------------------------------------------------------------------------------------------------------

function PanelPage:onScreenButton(Index, Pressed)

    -- not the base class for BACK: on a modifier page id it toggles the pin state on button 1
    if Index == BUTTON_INDEX_BACK then
        if Pressed then
            NHLController:getPageStack():popPage()
        end
        return
    end

    PageMaschine.onScreenButton(self, Index, Pressed)

end

------------------------------------------------------------------------------------------------------------------------

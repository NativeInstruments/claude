------------------------------------------------------------------------------------------------------------------------
-- Fireplace: a screensaver over both displays (see Screensaver.lua for when it opens and closes).
--
-- A modern linear fire burns over both screens (pictures made by make_frames.py), sparks rise from it and the pads
-- glow like a bed of embers.
--
-- The page borrows the id NI.HW.PAGE_TAP_TEMPO, which no page of the Maschine+ uses.
------------------------------------------------------------------------------------------------------------------------

require "Scripts/Shared/Pages/PageMaschine"
require "Scripts/Shared/Helpers/LedHelper"

local class = require 'Scripts/Shared/Helpers/classy'
FireplacePage = class( 'FireplacePage', PageMaschine )

FireplacePage.PAGE_ID = NI.HW.PAGE_TAP_TEMPO

-- Pictures, as in FireplacePage.txt: a strip of FRAMES frames per screen
local FRAMES = 40
local TICKS_PER_FRAME = 4 -- the controller timer runs at 50 ticks a second (measured): 12.5 frames a second

local SCREEN_WIDTH = 480
local SCREEN_HEIGHT = 272

-- Sparks rise from the flames: where they start, in the coordinates of both screens side by side
local SPARKS_PER_SCREEN = 5
local SPARK_X_MIN = 160
local SPARK_X_MAX = 800
local SPARK_Y_MIN = 120
local SPARK_Y_MAX = 180
local SPARK_SIZE = 3

local LEFT = 1
local RIGHT = 2

local ATTR_FRAME = NI.UTILS.Symbol("frame")
local ATTR_HEAT = NI.UTILS.Symbol("heat")

------------------------------------------------------------------------------------------------------------------------
-- The page
------------------------------------------------------------------------------------------------------------------------

function FireplacePage:__init(Controller)

    PageMaschine.__init(self, "FireplacePage", Controller)

    self.Frame = 0
    self.FrameTicks = 0
    self.Sparks = {}

    self:setupScreen()

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:setupScreen()

    self.Screen = ScreenMaschine(self)

    -- the pages expect screen buttons; the picture covers them
    for _, Screen in ipairs({ self.Screen.ScreenLeft, self.Screen.ScreenRight }) do
        local Bar = self.Screen:addScreenButtonBar(Screen, {"", "", "", ""}, "HeadButton")
        if Bar then
            Bar:setVisible(false)
        end
    end

    self.Fires = {}

    for Side, Screen in ipairs({ self.Screen.ScreenLeft, self.Screen.ScreenRight }) do

        self.Fires[Side] = NI.GUI.insertLabel(Screen, "FireplaceFlames")
        self.Fires[Side]:style("", "")
        self.Fires[Side]:setNoAlign(true)

        for Index = 1, SPARKS_PER_SCREEN do
            local Bar = NI.GUI.insertBar(Screen, "FireplaceSpark")
            Bar:style(NI.GUI.ALIGN_WIDGET_DOWN, "")
            Bar:setNoAlign(true)
            Bar:setVisible(false)
            self.Sparks[#self.Sparks + 1] = { Bar = Bar, Side = Side, Life = 0 }
        end

    end

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:setPinned()

    self.IsPinned = true -- always pinned

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:onShow(Show)

    if Show then

        self.Failed = false
        self:guarded(function()
            for Side = LEFT, RIGHT do
                self.Fires[Side]:setPos(0, 0)
            end
            for _, Spark in ipairs(self.Sparks) do
                Spark.Life = -math.random(1, 30) -- born at different times
                Spark.Bar:setVisible(false)
            end
            self:showFrame()
            self:resetEmbers()
        end)

    end

    PageMaschine.onShow(self, Show)

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:showFrame()

    for Side = LEFT, RIGHT do
        self.Fires[Side]:setAttribute(ATTR_FRAME, "f"..self.Frame)
    end

end

------------------------------------------------------------------------------------------------------------------------

-- A spark is born at the top of the flames, rises, wavers, cools from yellow to dark red and dies.
-- Life counts down to 0: a dead spark waits Life ticks (negative) before it is born again.
function FireplacePage:moveSpark(Spark)

    if Spark.Life > 0 then

        Spark.Life = Spark.Life - 1
        Spark.Age = Spark.Age + 1
        Spark.Y = Spark.Y - Spark.Rise
        Spark.X = Spark.X + Spark.Drift + math.sin(Spark.Age * 0.3 + Spark.Wobble) * 0.8

        local ScreenX = math.floor(Spark.X) - (Spark.Side == RIGHT and SCREEN_WIDTH or 0)
        if Spark.Y < 0 or ScreenX < 0 or ScreenX > SCREEN_WIDTH - SPARK_SIZE or Spark.Life == 0 then
            Spark.Life = -math.random(5, 40)
            Spark.Bar:setVisible(false)
            return
        end

        local Heat = math.max(1, math.min(4, math.ceil(4 * Spark.Life / Spark.MaxLife)))
        if Heat ~= Spark.Heat then
            Spark.Heat = Heat
            Spark.Bar:setAttribute(ATTR_HEAT, "h"..Heat)
        end
        Spark.Bar:setPos(ScreenX, math.floor(Spark.Y))

    elseif Spark.Life < 0 then

        Spark.Life = Spark.Life + 1

    else -- born

        local Left = Spark.Side == LEFT
        Spark.X = math.random(Left and SPARK_X_MIN or SCREEN_WIDTH, Left and SCREEN_WIDTH - 1 or SPARK_X_MAX)
        Spark.Y = math.random(SPARK_Y_MIN, SPARK_Y_MAX)
        Spark.Rise = math.random(15, 40) / 10
        Spark.Drift = math.random(-6, 6) / 10
        Spark.Wobble = math.random() * 6
        Spark.MaxLife = math.random(18, 45)
        Spark.Life = Spark.MaxLife
        Spark.Age = 0
        Spark.Heat = nil
        Spark.Bar:setVisible(true)

    end

end

------------------------------------------------------------------------------------------------------------------------

-- A script error stops the animation instead of repeating on every tick
function FireplacePage:guarded(Function)

    if self.Failed then
        return
    end

    local Ok, Error = pcall(Function)
    if not Ok then
        self.Failed = true
        print("FireplacePage stopped: "..tostring(Error))
    end

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:onControllerTimer()

    self:guarded(function()

        self.FrameTicks = self.FrameTicks + 1
        if self.FrameTicks >= TICKS_PER_FRAME then
            self.FrameTicks = 0
            self.Frame = (self.Frame + 1) % FRAMES
            self:showFrame()
        end

        -- sparks move on every second tick: they are tuned for 25 a second
        self.SparkPhase = not self.SparkPhase
        if self.SparkPhase then
            for _, Spark in ipairs(self.Sparks) do
                self:moveSpark(Spark)
            end
        end

    end)

end

------------------------------------------------------------------------------------------------------------------------

-- The pads are a bed of embers under the fire. Pad 1 is the bottom left one.
--
-- Each pad has a heat from 0 to 1: a base (the bottom rows and the middle columns are hotter), a slow glow of its
-- own (two sine waves with periods of a few seconds), a breath that the whole bed shares, and flares: now and then
-- a pad flares up, warms its neighbours, and cools down again over a second or two. The heat is smoothed and then
-- shown on a ladder of LED steps; a pad changes step only when its heat is well past the edge, so that the LEDs
-- glow and fade instead of jittering between two steps.
--
-- The Maschine+ pads take a colour from the palette and a brightness state, not free RGB. Palette (0-based):
-- 0 red, 1 orange, 2 light orange, 3 warm yellow. DIM_FLASH is a steady level between DIM and BRIGHT.
local EMBER_STEPS =
{
    { LEDHelper.LS_OFF, 0 },
    { LEDHelper.LS_DIM, 0 },
    { LEDHelper.LS_DIM_FLASH, 0 },
    { LEDHelper.LS_DIM_FLASH, 1 },
    { LEDHelper.LS_BRIGHT, 0 },
    { LEDHelper.LS_BRIGHT, 1 },
    { LEDHelper.LS_BRIGHT, 2 },
    { LEDHelper.LS_BRIGHT, 3 },
}
local EMBER_HYSTERESIS = 0.3       -- in steps
local EMBER_SMOOTHING = 0.18       -- per tick, towards the target heat
local FLARE_CHANCE = 0.012         -- per tick for the whole bed: about one flare every 3 seconds
local FLARE_DECAY = 0.94           -- per tick
local TWO_PI = 2 * math.pi
local TICKS_PER_SECOND = 25

function FireplacePage:resetEmbers()

    self.Tick = 0
    self.Embers = {}

    for Pad = 1, 16 do
        local Column = (Pad - 1) % 4
        local Row = math.floor((Pad - 1) / 4) -- 0 is the bottom row
        self.Embers[Pad] =
        {
            Column = Column,
            Row = Row,
            Base = 0.62 - Row * 0.15 + ((Column == 1 or Column == 2) and 0.07 or 0),
            Period1 = math.random(25, 60) / 10 * TICKS_PER_SECOND,
            Period2 = math.random(13, 30) / 10 * TICKS_PER_SECOND,
            Phase1 = math.random() * TWO_PI,
            Phase2 = math.random() * TWO_PI,
            Flare = 0,
            Heat = 0,       -- starts dark and warms up
            Step = 1,
        }
    end

end

function FireplacePage:flare()

    local Pad = math.random(1, 16)
    local Hot = self.Embers[Pad]
    -- flares start low in the bed more often
    if Hot.Row >= 2 and math.random() < 0.5 then
        return
    end

    local Size = math.random(25, 45) / 100
    for _, Ember in ipairs(self.Embers) do
        local Distance = math.abs(Ember.Column - Hot.Column) + math.abs(Ember.Row - Hot.Row)
        if Distance == 0 then
            Ember.Flare = math.max(Ember.Flare, Size)
        elseif Distance == 1 then
            Ember.Flare = math.max(Ember.Flare, Size * 0.45)
        end
    end

end

function FireplacePage:updatePadLEDs()

    -- every second tick: the embers are tuned for 25 a second
    self.PadPhase = not self.PadPhase
    if not self.PadPhase then
        return
    end

    self:guarded(function()

        if not self.Embers then
            self:resetEmbers()
        end

        self.Tick = self.Tick + 1
        local Tick = self.Tick

        -- the whole bed breathes with the fire
        local Breath = 0.06 * math.sin(TWO_PI * Tick / (3.1 * TICKS_PER_SECOND))
                     + 0.03 * math.sin(TWO_PI * Tick / (1.3 * TICKS_PER_SECOND))

        if math.random() < FLARE_CHANCE then
            self:flare()
        end

        for Pad, LedID in ipairs(HardwareControllerBase.PAD_LEDS) do

            local Ember = self.Embers[Pad]

            local Target = Ember.Base + Breath + Ember.Flare
                         + 0.09 * math.sin(TWO_PI * Tick / Ember.Period1 + Ember.Phase1)
                         + 0.05 * math.sin(TWO_PI * Tick / Ember.Period2 + Ember.Phase2)
            Ember.Flare = Ember.Flare * FLARE_DECAY
            Ember.Heat = Ember.Heat + (Target - Ember.Heat) * EMBER_SMOOTHING

            -- the step, with hysteresis
            local Exact = 1 + math.max(0, math.min(1, Ember.Heat)) * (#EMBER_STEPS - 1)
            if math.abs(Exact - Ember.Step) > 0.5 + EMBER_HYSTERESIS then
                Ember.Step = math.floor(Exact + 0.5)
            end

            local Step = EMBER_STEPS[Ember.Step]
            LEDHelper.setLEDState(LedID, Step[1], Step[2])

        end

    end)

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:updateScreenButtons(ForceUpdate)

    for Index = 1, 8 do
        ScreenHelper.updateButton(self.Screen.ScreenButton[Index], false, false, false, false, "", "HeadButton")
    end

    PageMaschine.updateScreenButtons(self, ForceUpdate)

end

------------------------------------------------------------------------------------------------------------------------
-- Input never reaches the page while it shows (Screensaver.onInput closes it); these are for safety

function FireplacePage:onScreenButton(Index, Pressed)

    if Pressed then
        NHLController:getPageStack():popPage()
    end

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:onScreenEncoder(Index, Value)
end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:onWheel(Inc)

    return true

end

------------------------------------------------------------------------------------------------------------------------

function FireplacePage:onPadEvent(PadIndex, Trigger, PadValue)

    return true

end

------------------------------------------------------------------------------------------------------------------------

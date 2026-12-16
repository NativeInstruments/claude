------------------------------------------------------------------------------------------------------------------------
-- Screensavers: the idle timer and the wake-up that the screensaver pages share.
--
-- A screensaver is a page registered with Screensaver.add(Name, PageID). After IDLE_SECONDS without a pad, button,
-- knob (touch or turn), wheel or touch strip, the controller's timer opens the one named by IDLE_SAVER. The first
-- touch of anything closes whichever screensaver shows and does nothing else: the press that wakes the device and
-- its release are swallowed, so a pad hit does not play a note and a button does not act.
--
-- They open only over pages the user can leave: not over dialogs, the busy and loading pages, the power page or the
-- welcome tour. Audio and the transport go on as before.
--
-- From a computer: touch Custom/<name>.start on the SD card (ssh) to open a screensaver at once.
--
-- The controller calls Screensaver.onInput for every input event and Screensaver.idleTick from its timer
-- (examples/screensaver/apply.py patches it).
------------------------------------------------------------------------------------------------------------------------

Screensaver = {}

local IDLE_SECONDS = 120
local IDLE_SAVER = "swarm"   -- the one the idle timer opens; the first one added when it is missing

-- After waking: ignore the rest of a knob turn or a touch strip swipe for this many ticks
local WAKE_GRACE_TICKS = 12

local START_FOLDER = "/run/media/mmcblk0p1/Native Instruments/Maschine Resources/Custom/"
local START_CHECK_TICKS = 25

local Savers = {}               -- in the order added: { Name =, PageID = }
local LastInputTime = os.time()
local GraceTicks = 0
local Swallowed = { switch = {}, pad = {} } -- presses that woke the device: their releases are swallowed too
local StartCheckCountdown = START_CHECK_TICKS
local StartCheckFailed = false

-- Pages a screensaver never covers. Constants a build lacks are nil and left out.
local BLOCKING_PAGES = {}
for _, Name in ipairs({
    "PAGE_BUSY", "PAGE_MH1071_LOADING", "PAGE_POWER", "PAGE_MODAL_DIALOG", "PAGE_TEXT_INPUT_DIALOG",
    "PAGE_SAVE_DIALOG", "PAGE_SAVE_AS", "PAGE_PROGRESS_DIALOG", "PAGE_FILE_BROWSER_DIALOG", "PAGE_NEW_DRIVE_DIALOG",
    "PAGE_DATA_TRACKING_DIALOG", "PAGE_USB_STORAGE_MODE", "PAGE_FACTORY_RESET", "PAGE_LOGIN",
    "PAGE_ENHANCEMENTS_UNLOCK", "PAGE_WARNING_PLUGIN_UPDATE", "PAGE_WARNING_SYSTEM_UPDATE",
    "PAGE_WARNING_SYSTEM_UPDATE_READY", "PAGE_WELCOME_ACTIVATING", "PAGE_WELCOME_ACTIVATION_SUCCESSFUL",
    "PAGE_WELCOME_CONFIRM_ACTIVATION", "PAGE_WELCOME_CONNECT_TO_WIFI", "PAGE_WELCOME_ERROR_TRY_AGAIN",
    "PAGE_WELCOME_LOGIN_SUCCESSFUL", "PAGE_WELCOME_SPLASH" }) do
    local PageID = NI.HW[Name]
    if PageID then
        BLOCKING_PAGES[PageID] = true
    end
end

------------------------------------------------------------------------------------------------------------------------

function Screensaver.add(Name, PageID)

    Savers[#Savers + 1] = { Name = Name, PageID = PageID }

end

------------------------------------------------------------------------------------------------------------------------

function Screensaver.has(Name)

    for _, Saver in ipairs(Savers) do
        if Saver.Name == Name then
            return true
        end
    end
    return false

end

------------------------------------------------------------------------------------------------------------------------

function Screensaver.isShowing()

    local Top = NHLController:getPageStack():getTopPage()
    for _, Saver in ipairs(Savers) do
        if Saver.PageID == Top then
            return true
        end
    end
    return false

end

------------------------------------------------------------------------------------------------------------------------

-- Opens the screensaver Name (or the idle one), unless one shows already
function Screensaver.show(Name)

    if Screensaver.isShowing() or #Savers == 0 then
        return
    end

    local Chosen = Savers[1]
    for _, Saver in ipairs(Savers) do
        if Saver.Name == (Name or IDLE_SAVER) then
            Chosen = Saver
        end
    end

    NHLController:getPageStack():pushPage(Chosen.PageID)

end

------------------------------------------------------------------------------------------------------------------------

-- Every input event of the controller passes here first. Returns true to swallow it.
-- Kind is "switch" (buttons and knob touches), "pad", "encoder", "wheel" or "touch".
function Screensaver.onInput(Controller, Kind, ID, Value)

    LastInputTime = os.time()

    local Pressable = Kind == "switch" or Kind == "pad"

    -- the release of the press that woke the device
    if Pressable and not Value and Swallowed[Kind][ID] then
        Swallowed[Kind][ID] = nil
        return true
    end

    if Screensaver.isShowing() then

        -- the release of something pressed before the screensaver opened (e.g. its button on the ADVANCED page):
        -- let it through, so that the controller knows the button is up, but stay asleep
        if Pressable and not Value then
            return false
        end

        if Pressable then
            Swallowed[Kind][ID] = true
        end

        NHLController:getPageStack():popPage()
        GraceTicks = WAKE_GRACE_TICKS
        return true

    end

    -- the rest of the turn or swipe that woke the device
    if GraceTicks > 0 and not Pressable then
        return true
    end

    return false

end

------------------------------------------------------------------------------------------------------------------------

local function anyButtonHeld(Controller)

    for _, Pressed in pairs(Controller.SwitchPressed or {}) do
        if Pressed then
            return true
        end
    end
    return false

end

------------------------------------------------------------------------------------------------------------------------

-- Opens a screensaver when Custom/<name>.start exists, and removes the file
local function checkStartFiles()

    StartCheckCountdown = StartCheckCountdown - 1
    if StartCheckCountdown > 0 or StartCheckFailed then
        return
    end
    StartCheckCountdown = START_CHECK_TICKS

    for _, Saver in ipairs(Savers) do
        local Path = START_FOLDER .. Saver.Name .. ".start"
        local File = io.open(Path, "r")
        if File then
            File:close()
            -- a file that cannot be removed would open the page again and again
            StartCheckFailed = not os.remove(Path)
            if Screensaver.isShowing() then
                NHLController:getPageStack():popPage()
            end
            Screensaver.show(Saver.Name)
        end
    end

end

------------------------------------------------------------------------------------------------------------------------

-- Called by the controller's timer, about 25 times a second
function Screensaver.idleTick(Controller)

    if GraceTicks > 0 then
        GraceTicks = GraceTicks - 1
    end

    checkStartFiles()

    if NI.UTILS.NativeOSHelpers.isFirstBoot() or Screensaver.isShowing() then
        LastInputTime = os.time()
        return
    end

    if os.time() - LastInputTime < IDLE_SECONDS then
        return
    end

    -- try again on the next tick: the dialog may close, the button may be let go
    if BLOCKING_PAGES[NHLController:getPageStack():getTopPage()] or anyButtonHeld(Controller) then
        return
    end

    Screensaver.show()

end

------------------------------------------------------------------------------------------------------------------------

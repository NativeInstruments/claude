------------------------------------------------------------------------------------------------------------------------
-- Swarm: a screensaver over both displays that plays itself (see Screensaver.lua for when it opens and closes).
--
-- A swarm in formation marches across both screens (the gap between them is just a gap) and drops bombs; a ship
-- flown by the computer dodges and shoots back; a saucer crosses the top now and then. Crystals sit in the
-- swarm: shooting one sets off a rainbow shockwave that takes its neighbours with it, and a show on the pads and
-- the group buttons. Waves get faster; when the swarm lands or the ship is out of lives, the game starts over.
--
-- Pads: a 4 x 4 map of the field (foes dim in their colours, crystals pulsing amber, the ship, its shots, bombs and
-- the saucer bright), explosions glow on them, and a ship hit, a cleared wave, game over and a crystal have their own
-- animations. Group buttons A-C show the lives.
--
-- Pictures by make_sprites.py; the page borrows the id NI.HW.PAGE_ARPEGGIATOR, which no page of the Maschine+ uses.
------------------------------------------------------------------------------------------------------------------------

require "Scripts/Shared/Pages/PageMaschine"
require "Scripts/Shared/Helpers/LedHelper"

local class = require 'Scripts/Shared/Helpers/classy'
SwarmPage = class( 'SwarmPage', PageMaschine )

SwarmPage.PAGE_ID = NI.HW.PAGE_ARPEGGIATOR

-- Picture sizes, [name] = { width, height, frames } (apply.py fills this in from make_sprites.py's sizes.json)
local SIZES = {}

local SCREEN_WIDTH = 480
local FIELD_WIDTH = 960
local FIELD_HEIGHT = 272
local GLOW = 4            -- every picture has this much room for its glow around the drawing

-- Formation
local COLUMNS = 10
local ROWS = 4
local CELL_X = 52
local CELL_Y = 30
local KINDS = { "Orb", "Jelly", "Jelly", "Beetle" }   -- per row, from the top
local POINTS = { 30, 20, 20, 10 }
local FORMATION_TOP = 40
local STEP_X = 6
local STEP_DOWN = 10
local EDGE = 8

-- Ship, shots, bombs
local SHIP_Y = 232
local SHIP_SPEED = 4
local SHOT_SPEED = 9
local SHOT_COOLDOWN = 16
local MAX_SHOTS = 1
local BOMB_SPEED = 3
local MAX_BOMBS = 6
local LIVES = 3

-- Crystals (the bonus targets), saucer
local BONUS_POINTS = 500
local SAUCER_POINTS = 300
local SAUCER_Y = 14
local SAUCER_SPEED = 3
local CHAIN_RADIUS = 80   -- foes this close to a crystal go up with it
local BONUS_SAFE_TICKS = 500 -- the ship leaves the crystals alone this long into a wave, so that they are seen

local TICKS_PER_STAR_FRAME = 2
local TICKS_PER_BOOM_FRAME = 2

local ATTR_FRAME = NI.UTILS.Symbol("frame")

local HiScore = 0         -- kept while the scripts stay loaded

-- Palette indices of the pad LEDs (0-based, see LedColors.lua) and their states
local RED, ORANGE, WARM_YELLOW, YELLOW, LIME, CYAN, MAGENTA, WHITE = 0, 1, 3, 4, 5, 8, 14, 16
local KIND_COLOURS = { Orb = MAGENTA, Jelly = CYAN, Beetle = LIME }
local OFF, DIM, MID, BRIGHT = LEDHelper.LS_OFF, LEDHelper.LS_DIM, LEDHelper.LS_DIM_FLASH, LEDHelper.LS_BRIGHT

-- The pads in a spiral from the top left corner inwards (pad 1 is the bottom left one)
local SPIRAL = { 13, 14, 15, 16, 12, 8, 4, 3, 2, 1, 5, 9, 10, 11, 7, 6 }

------------------------------------------------------------------------------------------------------------------------
-- Sprites over both screens: a widget on each screen, shown on the screens the sprite overlaps
------------------------------------------------------------------------------------------------------------------------

local function size(Name)

    local Size = SIZES[Name] or { 16, 16, 1 }
    return Size[1], Size[2], Size[3]

end

function SwarmPage:newSprite(Name, IsBar, Width, Height)

    local Sprite = { Shown = { false, false }, Name = Name }
    Sprite.W, Sprite.H = Width, Height
    if not Width then
        Sprite.W, Sprite.H = size(Name)
    end

    for Side, Screen in ipairs(self.Screens) do
        local Widget
        if IsBar then
            Widget = NI.GUI.insertBar(Screen, "Swarm"..Name)
            Widget:style(NI.GUI.ALIGN_WIDGET_DOWN, "")
        else
            Widget = NI.GUI.insertLabel(Screen, "Swarm"..Name)
            Widget:style("", "")
        end
        Widget:setNoAlign(true)
        Widget:setVisible(false)
        Sprite[Side] = Widget
    end

    return Sprite

end

-- X, Y: top left of the picture in the field (both screens side by side)
local function place(Sprite, X, Y)

    X = math.floor(X)
    Y = math.floor(Y)

    for Side = 1, 2 do
        local Offset = (Side - 1) * SCREEN_WIDTH
        local On = X < Offset + SCREEN_WIDTH and X + Sprite.W > Offset and Y > -Sprite.H + 2
        if On ~= Sprite.Shown[Side] then
            Sprite[Side]:setVisible(On)
            Sprite.Shown[Side] = On
            Sprite.LastX = nil
        end
    end

    if X ~= Sprite.LastX or Y ~= Sprite.LastY then
        Sprite.LastX, Sprite.LastY = X, Y
        for Side = 1, 2 do
            if Sprite.Shown[Side] then
                Sprite[Side]:setPos(X - (Side - 1) * SCREEN_WIDTH, Y)
            end
        end
    end

end

local function hide(Sprite)

    for Side = 1, 2 do
        if Sprite.Shown[Side] then
            Sprite[Side]:setVisible(false)
            Sprite.Shown[Side] = false
        end
    end

end

local function setFrame(Sprite, Frame)

    if Sprite.Frame ~= Frame then
        Sprite.Frame = Frame
        for Side = 1, 2 do
            Sprite[Side]:setAttribute(ATTR_FRAME, "f"..Frame)
        end
    end

end

local function setText(Sprite, Text)

    if Sprite.Text ~= Text then
        Sprite.Text = Text
        for Side = 1, 2 do
            Sprite[Side]:setText(Text)
        end
    end

end

local function clamp(Value, Min, Max)

    return math.max(Min, math.min(Max, Value))

end

local function overlaps(AX, AY, AW, AH, BX, BY, BW, BH)

    return AX < BX + BW and BX < AX + AW and AY < BY + BH and BY < AY + AH

end

------------------------------------------------------------------------------------------------------------------------
-- Setup
------------------------------------------------------------------------------------------------------------------------

function SwarmPage:__init(Controller)

    PageMaschine.__init(self, "SwarmPage", Controller)
    self:setupScreen()

end

function SwarmPage:setupScreen()

    self.Screen = ScreenMaschine(self)
    self.Screens = { self.Screen.ScreenLeft, self.Screen.ScreenRight }

    -- the pages expect screen buttons; the picture covers them
    for _, Screen in ipairs(self.Screens) do
        local Bar = self.Screen:addScreenButtonBar(Screen, {"", "", "", ""}, "HeadButton")
        if Bar then
            Bar:setVisible(false)
        end
    end

    -- back to front
    self.Stars = {}
    for Side, Screen in ipairs(self.Screens) do
        self.Stars[Side] = NI.GUI.insertLabel(Screen, Side == 1 and "SwarmStarsLeft" or "SwarmStarsRight")
        self.Stars[Side]:style("", "")
        self.Stars[Side]:setNoAlign(true)
    end

    self.Targets = {}
    for Row = 1, ROWS do
        for Column = 1, COLUMNS do
            local Target = { Row = Row, Column = Column }
            Target.Foe = self:newSprite(KINDS[Row])
            Target.Bonus = self:newSprite("Bonus")
            self.Targets[#self.Targets + 1] = Target
        end
    end

    self.Saucer = { Sprite = self:newSprite("Saucer") }
    self.Ship = { Sprite = self:newSprite("Ship") }

    self.Shots = {}
    for Index = 1, MAX_SHOTS + 1 do
        self.Shots[Index] = { Sprite = self:newSprite("Shot", true, 3, 12) }
    end
    self.Bombs = {}
    for Index = 1, MAX_BOMBS do
        self.Bombs[Index] = { Sprite = self:newSprite("Bomb") }
    end

    self.Booms = {}
    for Index = 1, 8 do
        self.Booms[Index] = { Sprite = self:newSprite("Boom") }
    end
    self.Shockwaves = {}
    for Index = 1, 2 do
        self.Shockwaves[Index] = { Sprite = self:newSprite("Shockwave") }
    end
    self.ShipBoom = { Sprite = self:newSprite("ShipBoom") }

    self.Popups = {}
    for Index = 1, 4 do
        self.Popups[Index] = { Sprite = self:newSprite("Popup", false, 80, 16) }
    end

    self.ScoreLabel = NI.GUI.insertLabel(self.Screens[1], "SwarmScore")
    self.ScoreLabel:style("", "")
    self.ScoreLabel:setNoAlign(true)
    self.WaveLabel = NI.GUI.insertLabel(self.Screens[2], "SwarmWave")
    self.WaveLabel:style("", "")
    self.WaveLabel:setNoAlign(true)
    self.HiLabel = NI.GUI.insertLabel(self.Screens[2], "SwarmHi")
    self.HiLabel:style("", "")
    self.HiLabel:setNoAlign(true)

    self.Messages = {}
    for Side, Screen in ipairs(self.Screens) do
        self.Messages[Side] = NI.GUI.insertLabel(Screen, "SwarmMessage")
        self.Messages[Side]:style("", "")
        self.Messages[Side]:setNoAlign(true)
        self.Messages[Side]:setVisible(false)
    end

    self.Flash = self:newSprite("Flash", true, SCREEN_WIDTH, FIELD_HEIGHT)

end

function SwarmPage:setPinned()

    self.IsPinned = true -- always pinned

end

function SwarmPage:onShow(Show)

    if Show then
        self.Failed = false
        self:guarded(function()
            for Side = 1, 2 do
                self.Stars[Side]:setPos(0, 0)
                self.Messages[Side]:setPos(0, 100)
            end
            self.ScoreLabel:setPos(10, 2)
            self.WaveLabel:setPos(10, 2)
            self.HiLabel:setPos(SCREEN_WIDTH - 170, 2)
            self:newGame()
        end)
    end

    PageMaschine.onShow(self, Show)

end

------------------------------------------------------------------------------------------------------------------------
-- Game
------------------------------------------------------------------------------------------------------------------------

function SwarmPage:newGame()

    self.Tick = 0
    self.Score = 0
    self.Lives = LIVES
    self.Wave = 1
    self.PadHeat = {}
    self.Show = nil
    self.Chain = {}
    for _, Pool in ipairs({ self.Shots, self.Bombs, self.Booms, self.Shockwaves, self.Popups }) do
        for _, Item in ipairs(Pool) do
            Item.Active = false
            hide(Item.Sprite)
        end
    end
    self.ShipBoom.Active = false
    hide(self.ShipBoom.Sprite)
    self.Saucer.Active = false
    hide(self.Saucer.Sprite)
    self.SaucerTicks = math.random(300, 600)
    self.FlashTicks = 0
    hide(self.Flash)
    self:newWave()

end

function SwarmPage:newWave()

    -- crystals: one in the first wave, then two, at random places
    local Bonuses = {}
    for _ = 1, (self.Wave == 1 and 1 or 2) do
        Bonuses[math.random(1, ROWS * COLUMNS)] = true
    end

    for Index, Target in ipairs(self.Targets) do
        Target.Alive = true
        Target.IsBonus = Bonuses[Index] == true
        Target.Sprite = Target.IsBonus and Target.Bonus or Target.Foe
        hide(Target.Foe)
        hide(Target.Bonus)
    end

    self.Alive = ROWS * COLUMNS
    self.FormationX = math.floor((FIELD_WIDTH - (COLUMNS - 1) * CELL_X - 33) / 2)
    self.FormationY = FORMATION_TOP - 150
    self.Direction = math.random(0, 1) == 0 and -1 or 1
    self.StepCountdown = 0
    self.AnimFrame = 0
    self.BombCountdown = 60

    self.Ship.X = (FIELD_WIDTH - size("Ship")) / 2
    self.Ship.Alive = true
    self.Ship.Blink = 0
    self.Ship.Cooldown = 20
    self.Aim = nil

    self.State = "intro"
    self.StateTicks = 0
    self.WaveTicks = 0
    self:message("WAVE", string.format("%02d", self.Wave))

end

function SwarmPage:message(Left, Right)

    -- not ipairs: it stops at the first nil, and nil hides the message
    local Texts = { Left, Right }
    for Side = 1, 2 do
        local Text = Texts[Side]
        if Text then
            self.Messages[Side]:setText(Text)
        end
        self.Messages[Side]:setVisible(Text ~= nil)
    end

end

-- Hit box of a target: the drawing without the glow
function SwarmPage:targetBox(Target)

    local W, H = size(Target.IsBonus and "Bonus" or KINDS[Target.Row])
    W, H = W - 2 * GLOW, H - 2 * GLOW
    local X = self.FormationX + (Target.Column - 1) * CELL_X + (33 - W) / 2
    local Y = self.FormationY + (Target.Row - 1) * CELL_Y + (24 - H)
    return X, Y, W, H

end

function SwarmPage:placeFormation()

    for _, Target in ipairs(self.Targets) do
        if Target.Alive then
            local X, Y = self:targetBox(Target)
            setFrame(Target.Sprite, self.AnimFrame)
            place(Target.Sprite, X - GLOW, Y - GLOW)
        end
    end

end

-- Left and right edge and bottom of the living formation
function SwarmPage:formationExtent()

    local Left, Right, Bottom = FIELD_WIDTH, 0, 0
    for _, Target in ipairs(self.Targets) do
        if Target.Alive then
            local X, Y, W, H = self:targetBox(Target)
            Left = math.min(Left, X)
            Right = math.max(Right, X + W)
            Bottom = math.max(Bottom, Y + H)
        end
    end
    return Left, Right, Bottom

end

function SwarmPage:stepFormation()

    self.StepCountdown = self.StepCountdown - 1
    if self.StepCountdown > 0 then
        return
    end
    -- the fewer are left, the faster they go; later waves are faster
    self.StepCountdown = clamp(math.floor(self.Alive / 4) + 1 - math.floor((self.Wave - 1) / 2), 1, 11)

    local Left, Right = self:formationExtent()
    if (self.Direction > 0 and Right + STEP_X > FIELD_WIDTH - EDGE) or (self.Direction < 0 and Left - STEP_X < EDGE) then
        self.FormationY = self.FormationY + STEP_DOWN
        self.Direction = -self.Direction
    else
        self.FormationX = self.FormationX + self.Direction * STEP_X
    end

    self.AnimFrame = 1 - self.AnimFrame
    self:placeFormation()

    local _, _, Bottom = self:formationExtent()
    if Bottom >= SHIP_Y - 2 then
        self:shipHit(true) -- landed: game over
    end

end

------------------------------------------------------------------------------------------------------------------------
-- Effects

function SwarmPage:boom(Pool, X, Y)

    for _, Boom in ipairs(Pool) do
        if not Boom.Active then
            Boom.Active = true
            Boom.Frame = 0
            Boom.Ticks = 0
            Boom.X = X - Boom.Sprite.W / 2
            Boom.Y = Y - Boom.Sprite.H / 2
            setFrame(Boom.Sprite, 0)
            place(Boom.Sprite, Boom.X, Boom.Y)
            return
        end
    end

end

function SwarmPage:updateBoom(Boom)

    if not Boom.Active then
        return
    end
    Boom.Ticks = Boom.Ticks + 1
    if Boom.Ticks % TICKS_PER_BOOM_FRAME == 0 then
        Boom.Frame = Boom.Frame + 1
        local _, _, Frames = size(Boom.Sprite.Name)
        if Boom.Frame >= Frames then
            Boom.Active = false
            hide(Boom.Sprite)
            return
        end
        setFrame(Boom.Sprite, Boom.Frame)
    end

end

function SwarmPage:popup(Text, X, Y)

    for _, Popup in ipairs(self.Popups) do
        if not Popup.Active then
            Popup.Active = true
            Popup.Ticks = 30
            Popup.X = X - 40
            Popup.Y = Y - 8
            setText(Popup.Sprite, Text)
            place(Popup.Sprite, Popup.X, Popup.Y)
            return
        end
    end

end

function SwarmPage:flash(Ticks)

    -- one picture per screen, both at the top left of their screen
    self.FlashTicks = Ticks
    for Side = 1, 2 do
        self.Flash[Side]:setPos(0, 0)
        self.Flash[Side]:setVisible(true)
        self.Flash.Shown[Side] = true
    end

end

-- Explosions glow on the pad under them
function SwarmPage:heatPads(X, Y, Heat)

    local Column = clamp(math.floor(X / (FIELD_WIDTH / 4)), 0, 3)
    local RowFromTop = clamp(math.floor(Y / (FIELD_HEIGHT / 4)), 0, 3)
    for Pad = 1, 16 do
        local C = (Pad - 1) % 4
        local R = 3 - math.floor((Pad - 1) / 4)
        local Distance = math.abs(C - Column) + math.abs(R - RowFromTop)
        local Add = Distance == 0 and Heat or (Distance == 1 and Heat * 0.45 or 0)
        self.PadHeat[Pad] = math.max(self.PadHeat[Pad] or 0, Add)
    end
    return (3 - RowFromTop) * 4 + Column + 1

end

------------------------------------------------------------------------------------------------------------------------
-- Hits

function SwarmPage:kill(Target, Chained)

    if not Target.Alive then
        return
    end
    Target.Alive = false
    self.Alive = self.Alive - 1
    hide(Target.Sprite)

    local X, Y, W, H = self:targetBox(Target)
    local CX, CY = X + W / 2, Y + H / 2

    if Target.IsBonus then

        self.Score = self.Score + BONUS_POINTS
        self:boom(self.Shockwaves, CX, CY)
        self:boom(self.Booms, CX, CY)
        self:popup("+"..BONUS_POINTS, CX, CY - 20)
        self:flash(3)
        local Pad = self:heatPads(CX, CY, 1)
        self.Show = { Ticks = 0, Pad = Pad }
        if self.State == "play" then
            self:message("CRYSTAL", "CHAIN!")
            self.MessageTicks = 45
        end
        -- the shockwave takes the neighbours, the nearest first
        for _, Other in ipairs(self.Targets) do
            if Other.Alive then
                local OX, OY, OW, OH = self:targetBox(Other)
                local Distance = math.sqrt((OX + OW / 2 - CX) ^ 2 + (OY + OH / 2 - CY) ^ 2)
                if Distance < CHAIN_RADIUS then
                    self.Chain[#self.Chain + 1] = { Target = Other, Ticks = math.floor(Distance / 8) + 2 }
                end
            end
        end

    else

        self.Score = self.Score + POINTS[Target.Row]
        self:boom(self.Booms, CX, CY)
        self:heatPads(CX, CY, Chained and 0.8 or 1)
        if Chained then
            self:popup("+"..POINTS[Target.Row], CX, CY - 14)
        end

    end

end

function SwarmPage:shipHit(Landed)

    if not self.Ship.Alive then
        return
    end
    self.Ship.Alive = false
    hide(self.Ship.Sprite)
    local W, H = size("Ship")
    self:boom({ self.ShipBoom }, self.Ship.X + W / 2, SHIP_Y + H / 2 - GLOW)
    self:flash(2)
    self.Lives = Landed and 0 or self.Lives - 1
    self.HitTicks = 0

    if self.Lives <= 0 then
        self.State = "gameover"
        self:message("GAME", "OVER")
    else
        self.State = "respawn"
    end
    self.StateTicks = 0

end

------------------------------------------------------------------------------------------------------------------------
-- The ship, flown by the computer: dodges bombs, prefers crystals and the saucer, misses now and then

function SwarmPage:flyShip()

    local Ship = self.Ship
    local W = size("Ship")
    local Centre = Ship.X + W / 2

    -- bombs about to fall on it
    local Dodge = 0
    for _, Bomb in ipairs(self.Bombs) do
        if Bomb.Active and Bomb.Y > SHIP_Y - 100 then
            local BX = Bomb.X + Bomb.Sprite.W / 2
            if math.abs(BX - Centre) < 30 then
                Dodge = BX < Centre and 1 or -1
            end
        end
    end

    -- a new target now and then, or when the old one is gone
    local Aim = self.Aim
    if not Aim or not Aim.Alive or self.Tick % 30 == 0 then
        local Best, BestScore = nil, math.huge
        for _, Target in ipairs(self.Targets) do
            if Target.Alive then
                local X, _, TW = self:targetBox(Target)
                local Score = math.abs(X + TW / 2 - Centre) + math.random(0, 40)
                if Target.IsBonus then
                    Score = self.WaveTicks > BONUS_SAFE_TICKS and Score - 200 or math.huge
                end
                if Score < BestScore then
                    Best, BestScore = Target, Score
                end
            end
        end
        self.Aim = Best
        self.AimOffset = math.random(-7, 7)
        Aim = Best
    end

    local AimX
    if self.Saucer.Active and math.abs(self.Saucer.X + self.Saucer.Sprite.W / 2 - Centre) < 120 then
        AimX = self.Saucer.X + self.Saucer.Sprite.W / 2 + self.Saucer.Direction * 40
    elseif Aim then
        local X, _, TW = self:targetBox(Aim)
        AimX = X + TW / 2 + self.Direction * 4 + self.AimOffset
    else
        AimX = Centre
    end
    if Dodge ~= 0 then
        AimX = Centre + Dodge * 50
    end

    Ship.X = clamp(Ship.X + clamp(AimX - Centre, -SHIP_SPEED, SHIP_SPEED), EDGE, FIELD_WIDTH - EDGE - W)

    if Ship.Blink > 0 then
        Ship.Blink = Ship.Blink - 1
        if Ship.Blink % 4 < 2 then
            hide(Ship.Sprite)
        else
            place(Ship.Sprite, Ship.X, SHIP_Y - GLOW)
        end
    else
        place(Ship.Sprite, Ship.X, SHIP_Y - GLOW)
    end

    Ship.Cooldown = math.max(0, Ship.Cooldown - 1)
    if Dodge == 0 and Ship.Cooldown == 0 and math.abs(AimX - Centre) < 9 and self:clearShot(Centre) then
        local Active = 0
        for _, Shot in ipairs(self.Shots) do
            Active = Active + (Shot.Active and 1 or 0)
        end
        if Active < MAX_SHOTS then
            for _, Shot in ipairs(self.Shots) do
                if not Shot.Active then
                    Shot.Active = true
                    Shot.X = Ship.X + W / 2 - 1
                    Shot.Y = SHIP_Y - 10
                    Ship.Cooldown = SHOT_COOLDOWN
                    break
                end
            end
        end
    end

end

-- Whether a shot from X would hit a crystal first while the crystals are still safe
function SwarmPage:clearShot(X)

    if self.WaveTicks > BONUS_SAFE_TICKS then
        return true
    end
    local Lowest = nil
    for _, Target in ipairs(self.Targets) do
        if Target.Alive then
            local TX, TY, TW = self:targetBox(Target)
            if X >= TX - 2 and X <= TX + TW + 2 and (not Lowest or TY > Lowest[2]) then
                Lowest = { Target, TY }
            end
        end
    end
    return not (Lowest and Lowest[1].IsBonus)

end

function SwarmPage:moveShots()

    for _, Shot in ipairs(self.Shots) do
        if Shot.Active then
            Shot.Y = Shot.Y - SHOT_SPEED
            local Hit = false

            -- while the crystals are safe, shots fly through them
            local BonusesSafe = self.WaveTicks <= BONUS_SAFE_TICKS
            for _, Target in ipairs(self.Targets) do
                if Target.Alive and not (Target.IsBonus and BonusesSafe) then
                    local X, Y, W, H = self:targetBox(Target)
                    if overlaps(Shot.X, Shot.Y, 3, 12, X, Y, W, H) then
                        self:kill(Target)
                        Hit = true
                        break
                    end
                end
            end

            local Saucer = self.Saucer
            if not Hit and Saucer.Active and overlaps(Shot.X, Shot.Y, 3, 12, Saucer.X + GLOW, SAUCER_Y + GLOW,
                                                      Saucer.Sprite.W - 2 * GLOW, Saucer.Sprite.H - 2 * GLOW) then
                Saucer.Active = false
                hide(Saucer.Sprite)
                local CX, CY = Saucer.X + Saucer.Sprite.W / 2, SAUCER_Y + Saucer.Sprite.H / 2
                self:boom(self.Booms, CX, CY)
                self:popup("+"..SAUCER_POINTS, CX, CY + 18)
                self:heatPads(CX, CY, 1)
                self.Score = self.Score + SAUCER_POINTS
                Hit = true
            end

            if Hit or Shot.Y < -12 then
                Shot.Active = false
                hide(Shot.Sprite)
            else
                place(Shot.Sprite, Shot.X, Shot.Y)
            end
        end
    end

end

function SwarmPage:dropBombs()

    self.BombCountdown = self.BombCountdown - 1
    if self.BombCountdown <= 0 and self.Alive > 0 then
        self.BombCountdown = math.max(14, 48 - self.Wave * 4) + math.random(0, 20)

        -- the lowest foe of a random column
        local Column = self.Targets[math.random(1, #self.Targets)].Column
        local Lowest = nil
        for _, Target in ipairs(self.Targets) do
            if Target.Alive and Target.Column == Column and (not Lowest or Target.Row > Lowest.Row) then
                Lowest = Target
            end
        end

        if Lowest then
            for _, Bomb in ipairs(self.Bombs) do
                if not Bomb.Active then
                    local X, Y, W, H = self:targetBox(Lowest)
                    Bomb.Active = true
                    Bomb.X = X + W / 2 - Bomb.Sprite.W / 2
                    Bomb.Y = Y + H - GLOW
                    break
                end
            end
        end
    end

    local W, H = size("Ship")
    for _, Bomb in ipairs(self.Bombs) do
        if Bomb.Active then
            Bomb.Y = Bomb.Y + BOMB_SPEED + math.min(2, self.Wave * 0.25)
            setFrame(Bomb.Sprite, math.floor(self.Tick / 4) % 2)
            local Inner = Bomb.Sprite.W - 2 * GLOW
            if self.Ship.Alive and self.Ship.Blink == 0
                and overlaps(Bomb.X + GLOW, Bomb.Y + GLOW, Inner, Bomb.Sprite.H - 2 * GLOW,
                             self.Ship.X + GLOW, SHIP_Y, W - 2 * GLOW, H - 2 * GLOW) then
                Bomb.Active = false
                hide(Bomb.Sprite)
                self:shipHit(false)
            elseif Bomb.Y > 262 - Bomb.Sprite.H + GLOW then
                Bomb.Active = false
                hide(Bomb.Sprite)
                self:boom(self.Booms, Bomb.X + Bomb.Sprite.W / 2, 258)
            else
                place(Bomb.Sprite, Bomb.X, Bomb.Y)
            end
        end
    end

end

function SwarmPage:flySaucer()

    local Saucer = self.Saucer
    if not Saucer.Active then
        self.SaucerTicks = self.SaucerTicks - 1
        if self.SaucerTicks <= 0 then
            self.SaucerTicks = math.random(450, 800)
            Saucer.Active = true
            Saucer.Direction = math.random(0, 1) == 0 and -1 or 1
            Saucer.X = Saucer.Direction > 0 and -Saucer.Sprite.W or FIELD_WIDTH
        end
        return
    end

    Saucer.X = Saucer.X + Saucer.Direction * SAUCER_SPEED
    setFrame(Saucer.Sprite, math.floor(self.Tick / 6) % 2)
    if Saucer.X < -Saucer.Sprite.W - 2 or Saucer.X > FIELD_WIDTH + 2 then
        Saucer.Active = false
        hide(Saucer.Sprite)
    else
        place(Saucer.Sprite, Saucer.X, SAUCER_Y)
    end

end

------------------------------------------------------------------------------------------------------------------------
-- Every tick

function SwarmPage:step()

    self.Tick = self.Tick + 1
    self.StateTicks = self.StateTicks + 1
    self.WaveTicks = self.WaveTicks + 1

    -- background
    if self.Tick % TICKS_PER_STAR_FRAME == 0 then
        local _, _, Frames = size("Stars-Left")
        local Frame = math.floor(self.Tick / TICKS_PER_STAR_FRAME) % Frames
        for Side = 1, 2 do
            self.Stars[Side]:setAttribute(ATTR_FRAME, "f"..Frame)
        end
    end

    if self.State == "intro" then

        self.FormationY = math.min(FORMATION_TOP, self.FormationY + 4)
        self:placeFormation()
        place(self.Ship.Sprite, self.Ship.X, SHIP_Y - GLOW)
        if self.FormationY >= FORMATION_TOP and self.StateTicks > 50 then
            self.State = "play"
            self:message(nil, nil)
        end

    elseif self.State == "play" or self.State == "respawn" then

        if self.State == "play" then
            self:flyShip()
        elseif self.StateTicks > 50 then
            self.State = "play"
            self.Ship.Alive = true
            self.Ship.Blink = 40
            self.Ship.X = (FIELD_WIDTH - size("Ship")) / 2
        end

        self:moveShots()
        self:dropBombs()
        self:flySaucer()
        self:stepFormation()

        -- the shockwave's chain reaction
        for Index = #self.Chain, 1, -1 do
            local Link = self.Chain[Index]
            Link.Ticks = Link.Ticks - 1
            if Link.Ticks <= 0 then
                table.remove(self.Chain, Index)
                self:kill(Link.Target, true)
            end
        end

        if self.Alive == 0 and self.State == "play" then
            self.State = "cleared"
            self.StateTicks = 0
            self:message("WAVE", "CLEARED")
        end

    elseif self.State == "cleared" then

        self:moveShots()
        if self.StateTicks > 70 then
            self.Wave = self.Wave + 1
            self:clearShotsAndBombs()
            self:newWave()
        end

    elseif self.State == "gameover" then

        if self.StateTicks > 100 then
            self:newGame()
        end

    end

    for _, Pool in ipairs({ self.Booms, self.Shockwaves }) do
        for _, Boom in ipairs(Pool) do
            self:updateBoom(Boom)
        end
    end
    self:updateBoom(self.ShipBoom)

    for _, Popup in ipairs(self.Popups) do
        if Popup.Active then
            Popup.Ticks = Popup.Ticks - 1
            Popup.Y = Popup.Y - 1
            if Popup.Ticks <= 0 then
                Popup.Active = false
                hide(Popup.Sprite)
            else
                place(Popup.Sprite, Popup.X, Popup.Y)
            end
        end
    end

    if self.FlashTicks > 0 then
        self.FlashTicks = self.FlashTicks - 1
        if self.FlashTicks == 0 then
            hide(self.Flash)
        end
    end

    if self.MessageTicks then
        self.MessageTicks = self.MessageTicks - 1
        if self.MessageTicks <= 0 then
            self.MessageTicks = nil
            if self.State == "play" then
                self:message(nil, nil)
            end
        end
    end

    HiScore = math.max(HiScore, self.Score)
    local ScoreText = string.format("SCORE %06d", self.Score)
    if ScoreText ~= self.ScoreText then
        self.ScoreText = ScoreText
        self.ScoreLabel:setText(ScoreText)
        self.HiLabel:setText(string.format("HI %06d", HiScore))
    end
    local WaveText = string.format("WAVE %02d   LIVES %d", self.Wave, math.max(0, self.Lives))
    if WaveText ~= self.WaveText then
        self.WaveText = WaveText
        self.WaveLabel:setText(WaveText)
    end

end

function SwarmPage:clearShotsAndBombs()

    for _, Pool in ipairs({ self.Shots, self.Bombs }) do
        for _, Item in ipairs(Pool) do
            Item.Active = false
            hide(Item.Sprite)
        end
    end
    self.Chain = {}

end

-- A script error stops the game instead of repeating on every tick
function SwarmPage:guarded(Function)

    if self.Failed then
        return
    end

    local Ok, Error = pcall(Function)
    if not Ok then
        self.Failed = true
        print("SwarmPage stopped: "..tostring(Error))
    end

end

-- The controller timer runs at 50 ticks a second (measured on the device); the game is tuned for 25
function SwarmPage:onControllerTimer()

    self.TimerPhase = not self.TimerPhase
    if self.TimerPhase then
        self:guarded(function() self:step() end)
    end

end

------------------------------------------------------------------------------------------------------------------------
-- Pads and group buttons
------------------------------------------------------------------------------------------------------------------------

-- The crystal's show, by ticks since the hit: a white flash, a rainbow ring from the pad of the hit outwards, a
-- rainbow spiral from the corner inwards, then all pads pulse in a moving rainbow and fade.
local function bonusShow(Show, Pad)

    local S = Show.Ticks
    local Column, Row = (Pad - 1) % 4, math.floor((Pad - 1) / 4)
    local HitColumn, HitRow = (Show.Pad - 1) % 4, math.floor((Show.Pad - 1) / 4)

    if S < 5 then
        return BRIGHT, WHITE
    elseif S < 35 then
        local Radius = (S - 5) / 5
        local Distance = math.sqrt((Column - HitColumn) ^ 2 + (Row - HitRow) ^ 2)
        local Hue = math.floor(Distance * 3 + S / 2) % 16
        if math.abs(Distance - Radius) < 0.7 then
            return BRIGHT, Hue
        elseif Distance < Radius then
            return DIM, Hue
        end
        return OFF, 0
    elseif S < 75 then
        local Head = (S - 35) / 2.5
        for Index, SpiralPad in ipairs(SPIRAL) do
            if SpiralPad == Pad then
                local Age = Head - Index
                if Age < 0 then
                    return OFF, 0
                end
                local Hue = (Index - 1) % 16
                if Age < 2 then
                    return BRIGHT, Hue
                elseif Age < 5 then
                    return MID, Hue
                elseif Age < 9 then
                    return DIM, Hue
                end
                return OFF, 0
            end
        end
        return OFF, 0
    else
        local Hue = math.floor(S / 2 + Row + Column) % 16
        local Fade = S - 75
        if Fade < 10 then
            return (math.floor(S / 3) % 2 == 0) and BRIGHT or MID, Hue
        elseif Fade < 20 then
            return DIM, Hue
        end
        return OFF, 0
    end

end

function SwarmPage:padContents()

    -- what is in each cell of the 4 x 4 map: the brightest thing wins
    local Cells = {}
    local function mark(X, Y, Priority, State, Colour)
        local Column = clamp(math.floor(X / (FIELD_WIDTH / 4)), 0, 3)
        local RowFromTop = clamp(math.floor(Y / (FIELD_HEIGHT / 4)), 0, 3)
        local Pad = (3 - RowFromTop) * 4 + Column + 1
        if not Cells[Pad] or Cells[Pad][1] < Priority then
            Cells[Pad] = { Priority, State, Colour }
        end
    end

    local Pulse = math.floor(self.Tick / 6) % 2 == 0
    for _, Target in ipairs(self.Targets) do
        if Target.Alive then
            local X, Y, W, H = self:targetBox(Target)
            if Target.IsBonus then
                mark(X + W / 2, Y + H / 2, 3, Pulse and BRIGHT or MID, WARM_YELLOW)
            else
                mark(X + W / 2, Y + H / 2, 1, DIM, KIND_COLOURS[KINDS[Target.Row]])
            end
        end
    end
    for _, Bomb in ipairs(self.Bombs) do
        if Bomb.Active then
            mark(Bomb.X + Bomb.Sprite.W / 2, Bomb.Y + Bomb.Sprite.H / 2, 2, MID, ORANGE)
        end
    end
    if self.Saucer.Active then
        mark(self.Saucer.X + self.Saucer.Sprite.W / 2, SAUCER_Y + 10, 4, BRIGHT, math.floor(self.Tick / 3) % 16)
    end
    for _, Shot in ipairs(self.Shots) do
        if Shot.Active then
            mark(Shot.X, Shot.Y, 5, BRIGHT, WHITE)
        end
    end
    if self.Ship.Alive and (self.Ship.Blink == 0 or self.Ship.Blink % 4 >= 2) then
        mark(self.Ship.X + 20, SHIP_Y + 10, 6, BRIGHT, CYAN)
    end
    return Cells

end

function SwarmPage:updatePadLEDs()

    self.PadPhase = not self.PadPhase
    if not self.PadPhase then
        return -- 25 times a second, like the game
    end

    self:guarded(function()

        if not self.Tick then
            return
        end

        local Cells = self:padContents()
        if self.Show then
            self.Show.Ticks = self.Show.Ticks + 1
            if self.Show.Ticks > 95 then
                self.Show = nil
            end
        end

        for Pad, LedID in ipairs(HardwareControllerBase.PAD_LEDS) do

            local State, Colour = OFF, 0
            local Row = math.floor((Pad - 1) / 4)          -- 0 is the bottom row
            local Column = (Pad - 1) % 4
            local Heat = (self.PadHeat[Pad] or 0) * 0.86
            self.PadHeat[Pad] = Heat

            if self.Show then
                State, Colour = bonusShow(self.Show, Pad)

            elseif self.State == "gameover" then
                -- red fills the pads from the top, then they all pulse
                local Filled = math.floor(self.StateTicks / 6)
                if 3 - Row < Filled then
                    State, Colour = (self.StateTicks > 30 and math.floor(self.StateTicks / 8) % 2 == 0) and MID or BRIGHT, RED
                end

            elseif self.State == "cleared" then
                -- a rainbow running diagonally over the pads
                State, Colour = BRIGHT, math.floor(self.StateTicks / 2 + Row + Column) % 16

            elseif self.State == "respawn" and self.StateTicks < 24 then
                State, Colour = self.StateTicks < 8 and BRIGHT or (self.StateTicks < 16 and MID or DIM), RED

            elseif Heat > 0.6 then
                State, Colour = BRIGHT, YELLOW
            elseif Heat > 0.35 then
                State, Colour = BRIGHT, ORANGE
            elseif Heat > 0.15 then
                State, Colour = MID, RED

            elseif Cells[Pad] then
                State, Colour = Cells[Pad][2], Cells[Pad][3]
            end

            LEDHelper.setLEDState(LedID, State, Colour)

        end

    end)

end

-- Group buttons: A-C the lives; during the crystal's show a rainbow runs over all eight
function SwarmPage:updateGroupLEDs()

    self:guarded(function()

        local LEDs = MaschineStudioController.GROUP_LEDS
        if not LEDs or not self.Tick then
            return
        end

        for Index, LedID in ipairs(LEDs) do
            local State, Colour = OFF, 0
            if self.Show then
                local S = self.Show.Ticks
                Colour = (Index * 2 + math.floor(S / 2)) % 16
                State = ((Index + math.floor(S / 2)) % 3 == 0) and BRIGHT or DIM
            elseif Index <= LIVES and Index <= self.Lives then
                State, Colour = BRIGHT, CYAN
            elseif Index == 8 and self.Saucer.Active then
                State, Colour = (math.floor(self.Tick / 4) % 2 == 0) and BRIGHT or OFF, RED
            end
            LEDHelper.setLEDState(LedID, State, Colour)
        end

    end)

end

------------------------------------------------------------------------------------------------------------------------

function SwarmPage:updateScreenButtons(ForceUpdate)

    for Index = 1, 8 do
        ScreenHelper.updateButton(self.Screen.ScreenButton[Index], false, false, false, false, "", "HeadButton")
    end

    PageMaschine.updateScreenButtons(self, ForceUpdate)

end

-- Input never reaches the page while it shows (Screensaver.onInput closes it); these are for safety

function SwarmPage:onScreenButton(Index, Pressed)

    if Pressed then
        NHLController:getPageStack():popPage()
    end

end

function SwarmPage:onScreenEncoder(Index, Value)
end

function SwarmPage:onWheel(Inc)

    return true

end

function SwarmPage:onPadEvent(PadIndex, Trigger, PadValue)

    return true

end

------------------------------------------------------------------------------------------------------------------------

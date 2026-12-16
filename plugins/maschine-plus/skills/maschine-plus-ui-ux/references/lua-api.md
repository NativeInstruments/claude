# The Lua API of Maschine 3.7.3

Every name the hardware scripts of Maschine 3.7.3 can reach in the `NI` tables and on Maschine's objects,
read from the Lua state on a Maschine+. Names only: for the arguments and what a call returns, look up a call in
the built-in scripts (references/lua.md, "The API"). Functions are called with `.`, methods with `:`. A member
that a type inherits is listed only with the type that defines it. Members are methods, a few are fields, and
`new` is a constructor.

## The global objects

- `App`: `NI.DATA.Maschine`
- `NHLController`: `NI.HW.MH1071`
- `GlobalResourceLoader`: `LuaResourceLoader`

## NI.ACCESSIBILITY

### `NI.ACCESSIBILITY`

Functions: getCurrentPageSpeechAssistanceMessage, getMessageForParameterName, getMessageForParameterValue.

## NI.APP

### `NI.APP` (a type)

Members: getRecentFilenameAt, getRecentFilesSize, isDebugVersion, isDemoMode, isFeatureOn, isHeadless, isKompleteKontrol, isNativeOS, isNoHardwareService, isStandalone.

## NI.DATA

### `NI.DATA`

Functions: addMasterVolumeWheelDelta, findFirstUnusedSectionKeyAfterLast, getArpeggiator, getArpeggiatorPresetParameter, getArpeggiatorPresetParameterJam, getArpeggiatorRateParameter, getArpeggiatorRateUnitParameter, getKeySwitchNote, getKeySwitchNoteName, getMasterVolume, getScaleEngine.

Constants: ANALYSIS_FINISHED, ANALYSIS_NOT_STARTED, ANALYSIS_PARAMETERS_SWAPPED, ANALYSIS_STARTED, BPM_MODE_AUTO, BPM_MODE_MANUAL, COLOR_AUTO, COLOR_DEFAULT, COLOR_PALETTE_MAX, COLOR_USE_GROUPCOLOR, COLOR_WHITE, CONST_PARAMETERS_PER_PAGE, DB_BANKS, DB_CATEGORIES, DB_FAVORITES, DB_FILETYPES, DB_LIBRARIES, DB_MODES, DB_PRESETS, DB_PRODUCTS, DB_SUBCATEGORIES, DEFAULT_MIDI_INPUT_FOCUS, DEFAULT_MIDI_INPUT_NONE, FOCUS_ENTITY_CLIP, FOCUS_ENTITY_PATTERN, GROUPS_PER_BANK, INSERT_MODE_BROWSING, INSERT_MODE_FRESH, INSERT_MODE_OFF, KEY_DOWN, KEY_ENTER, KEY_LEFT, KEY_NONE, KEY_RIGHT, KEY_UP, LEVEL_SOURCE_GROUP, LEVEL_SOURCE_INPUT, LEVEL_SOURCE_MASTERCUE, LEVEL_SOURCE_SOUND, LEVEL_TAB_GROUP, LEVEL_TAB_SONG, LEVEL_TAB_SOUND, MIDI_RECALL_LOCK, MIDI_RECALL_SCENE, MIDI_RECALL_SECTION, MIDI_RECALL_TRIGGER_NONE, MIDI_RECALL_TRIGGER_NOTE, MIDI_RECALL_TRIGGER_PROG, MIX_TO_HEADPHONES_OFF, MIX_TO_HEADPHONES_ON, MODE_AUTO, MODE_DETECT, MODE_GRID, MODE_LOOP, MODE_MANUAL, MODE_SPLIT, MODE_SYNC, PAGE_BROWSE, PAGE_INSTANCE, PLAYPOSITION_TOUCHSTRIP_OFF, PLAYPOSITION_TOUCHSTRIP_ON, PLAYPOSITION_TOUCHSTRIP_REC_ONLY, SOURCE_EXTERNAL_MONO, SOURCE_EXTERNAL_STEREO, SOURCE_INTERNAL, WIFI_STATUS_CONNECTED, WIFI_STATUS_CONNECTING, WIFI_STATUS_NOT_CONNECTED.

### `NI.DATA.AE::TransportInfo` (a type)

Members: getPosition, getPositionAsTicks, new.

### `NI.DATA.ActivationManager` (a type)

Members: activateWithHardwareSerial, cancelNtkTasks, getAuth0QrCodePicture, getAuth0UserCode, getAuth0UserCodeURL, getLoggedUsername, isAuth0UserCodeReceived, loginWithCredentials, logout, retrieveOwnedProductsAndActivate, setActivationCanceledCallback, setActivationSuccessfulCallback, setAuth0LoginSuccessfulCallback, setLoginCanceledCallback, setProductIsMissingCallback, startAuth0Login.

### `NI.DATA.Arpeggiator` (a type)

Members: getDynamicParameter, getFocusPageParameter, getGateParameter, getHoldParameter, getInversionParameter, getMaxKeyParameter, getMinKeyParameter, getNumPages, getOctavesParameter, getOffsetParameter, getParameterByPosition, getRepeatParameter, getRetriggerParameter, getSequenceParameter, getTypeParameter.

### `NI.DATA.ArrangerAccess`

Functions: createSectionIfKeyUnused, focusSectionAndSetLoop, getArrangerOffsetParameter, getArrangerZoomParameter, getFocusedSectionSongPos, insertPatternAndFocus, insertSection, isSongFocusEntityChanged, toggleSongFocusEntity.

### `NI.DATA.ArrangerState` (a type)

Members: isFocusChanged, isIdeaSpaceFocused, isViewChanged, isViewInIdeaSpace, new.

### `NI.DATA.AudioExportOptions` (a type)

Members: getBitDepthParameter, getBitRateParameter, getFileTypeParameter, getLoopOptimizeParameter, getNormalizeParameter, getOutputRangeParameter, getOutputSourceParameter, getSamplerateParameter, getSceneScopeParameter, getSplitBySectionParameter, new.

### `NI.DATA.AudioInputParameter` (a type)

Members: getExternalSourceIndex, getListItemAsString, getListSize, getValueAsIndex, isCurrentValueValid.

### `NI.DATA.AudioModule` (a type)

Members: getSampleName, getTuneParameter, isLoopMode.

### `NI.DATA.AudioModuleAlgorithms`

Functions: getAudioLoopLength.

### `NI.DATA.AudioOutputParameter` (a type)

Members: getListItemAsString, getListSize, getValueAsIndex, isCurrentValueValid.

### `NI.DATA.BoolParameter` (a type)

Members: getValue, isBipolar.

### `NI.DATA.BrowserControllerDeferredSearch` (a type)

Members: selectPrevOrNextVisibleFileType, setAttributeSingleSelection, setBankChainSelection, setFileTypeSelection, setProductGroupSelection, setUserMode.

### `NI.DATA.Chain` (a type)

Members: getSlots, isAnySlotChanged, isChanged, isSizeChanged.

### `NI.DATA.ChainAccess`

Functions: createModuleOrLoadDefault, isFirstSlotMovable, moveSlot, removeModule, removeSlot, setFocusSlot, shiftSlotFocus.

### `NI.DATA.ClipEvent` (a type)

Members: getEventPattern.

### `NI.DATA.ClipEventAccess`

Functions: setClipEventLength.

### `NI.DATA.ColorParameter` (a type)

Members: getValue, isUseDefaultColor.

### `NI.DATA.ControllerContextBase` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.DATA.Cymbal` (a type)

Members: getCymbalTuneParameter, new.

### `NI.DATA.DB3Access`

Functions: addUserContentPath, getUserContentAsPaths, rescanAllContentPaths.

### `NI.DATA.DefaultColorInfo`

Functions: getColorName.

### `NI.DATA.DoubleParameter` (a type)

Members: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar, setCapacitiveMode.

### `NI.DATA.EnumParameter` (a type)

Members: getAsShortString, getAsString, getMax, getMin, getValue, getValueConverted, isBipolar.

### `NI.DATA.Event` (a type)

Members: isEventEqual, new.

### `NI.DATA.EventInputParameter` (a type)

Members: getListItemAsString, getListSize, getValue, getValueAsIndex, isCurrentValueValid.

### `NI.DATA.EventOutputParameter` (a type)

Members: getListItemAsString, getListSize, getValue, getValueAsIndex, isCurrentValueValid.

### `NI.DATA.EventPattern` (a type)

Members: getColorParameter, getGroupSequence, getLengthParameter, getNameParameter, getSoundSequence, getStartParameter, isEmpty, isGroupSequenceChanged, isSoundSequenceChanged, new.

### `NI.DATA.EventPatternAccess`

Functions: canDoublePattern, changeFocusClipEventLength, changeFocusClipEventPosition, changeFocusClipEventStart, createRandomSoundSequence, doubleFocusPatternOrClipEvent, doublePattern, getLastJogWheelModifiedNoteValueString, getSoundNoteEvents, hasFocusedPatternAutomaticLength, incDecPatternDefaultLengthCoarse, incDecPatternDefaultLengthFine, incrementExplicitLength, incrementPosition, incrementStart, insertSoundEventStepMode, modifySelectedNotesByJogWheel, removeEventsByPadIndex, removeSoundEvents, removeSoundEventsStepMode, resetSoundSequence, selectNoteEventsByHWPadIndexes, setAudioLoopEnabled, setColor, setExplicitLength, setLengthInBars, toggleAudioLoop.

### `NI.DATA.EventPatternAlgorithms`

Functions: isAudioLoopEnabled.

### `NI.DATA.EventPatternTools`

Functions: allEventsSelectedForNote, allEventsSelectedForSound, anyNoteEventHasLessVelocity, canSelectPrevNextEvent, deselectAllEvents, getNoteEventByNote, getNumSelectedNoteEventsInPatternRange, getSelectedNoteEventPosition, getSelectedNoteEventsLength, getSelectedNoteEventsPitch, getSelectedNoteEventsProbability, getSelectedNoteEventsVelocity, hasEventsForNote, hasEventsForSound, hasNoteEditEvents, modifySelectedNoteEventsLength, modifySelectedNoteEventsPitch, modifySelectedNoteEventsProbability, modifySelectedNoteEventsVelocity, nudgeEventsInPatternRange, quantizeNoteEvents, quantizeNoteEventsInFocusedSound, removeAllEventsFromFocusedSound, removeAllEventsFromGroup, removeModulationEvents, removeNoteAndAudioEvents, removeNoteAndAudioEventsFromFocusedSound, selectAllEvents, selectAudioEvents, selectNoteEvents, selectNoteEventsInTime, selectPrevNextEvent, setNoteEventsVelocity, toggleEventSelectionByNote, toggleEventSelectionBySound, transposeNoteEvents.

Constants: COND_EQUAL, COND_GREATER, COND_GREATER_EQUAL, COND_LESS, COND_LESS_EQUAL.

### `NI.DATA.EventSet` (a type)

Members: clear, empty, insert, size.

### `NI.DATA.FileAccess`

Functions: load, loadSlotInsertMode.

### `NI.DATA.FileLocation` (a type)

Members: new.

### `NI.DATA.FinishedRecordingHandler` (a type)

Members: getTargetGroup, getTargetPattern.

### `NI.DATA.FloatParameter` (a type)

Members: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar, setCapacitiveMode.

### `NI.DATA.FocusSampleAccess`

Functions: copy, cut, duplicate, fadeIn, fadeOut, normalize, paste, removeDC, reverse, silence, timestretch, truncate.

### `NI.DATA.ForwardParameter` (a type)

Members: getParameter.

### `NI.DATA.Group` (a type)

Members: getAux1LevelParameter, getAux2LevelParameter, getChordModeParameter, getClipEventBankParameter, getClipSequence, getColorParameter, getCueEnabledParameter, getFirstPattern, getFocusPatternBankIndexParameter, getHeadRoom, getKeyboardModeEnabledParameter, getKeyboardScaleEngineActiveParameter, getLabel, getLastActiveChordModeParameter, getLevel, getLevelNoDecay, getLevelParameter, getMidiInputKitMode, getMuteParameter, getPanParameter, getPatternEditorVerticalZoomParameterHW, getPatternEditorVerticalZoomParameterSW, getPatterns, getPerformanceFX, getPlaceholderName, getRootNoteParameter, getSamplingVisibleParameter, getSounds, getStepModeEnabledParameter, getStrummingModeParameter, getTuneOffsetIncrementScaling, getTuneOffsetParameter, getViewRootParameter, isReplacementClipRecordingActive, new.

### `NI.DATA.GroupAccess`

Functions: bounceSelectedSounds, canDoubleClipEvent, canShiftFocusedPattern, createClipEvent, createPattern, deleteFocusPattern, deletePattern, doubleClipEvent, duplicateClipEventReplace, duplicateFocusClipEvent, duplicatePattern, duplicatePatternReplace, duplicateSound, hasPrevNextClipEvent, insertPattern, insertPatternAndFocus, isMuteExclusive, offsetSoundsTuneParam, removeClipBank, removeClipEvent, setAllSoundsSelected, setFocusClipEvent, setFocusSound, setFocusSoundNonRepeating, setGroupColor, setKeyboardMode, setMuteAllSounds, setMuteExclusive, setSelectedSoundsColor, shiftClipEventFocus, shiftFocusedPattern, shiftPatternFocus, shiftSoundFocus, toggleKeyboardMode, transposeNoteView, transposeRootNote.

### `NI.DATA.GroupAlgorithms`

Functions: canTransposeRootNote, findNextTickNotInClip, getClipEventByIndex, hasLocationIssues, isNextFocusedPatternSlotNeedingNewPattern.

### `NI.DATA.Groups` (a type)

Members: at, calcIndex, getFocusObject, isFocusObjectChanged, isInSelection, isSelectionChanged, isSizeChanged, new, size.

### `NI.DATA.HardwareInputManager` (a type)

Members: onButton, onHWFileResult, onHWTextResult.

### `NI.DATA.Hihat` (a type)

Members: getHihatTuneParameter, new.

### `NI.DATA.IdeaSpaceAccess`

Functions: canShiftFocusedScene, createScene, duplicateScene, duplicateSceneReplace, focusScene, insertSceneAfterFocusScene, makeSceneUnique, removeFocusSceneBank, removeScene, shiftFocusedScene, shiftSceneFocus, toggleSceneTempo.

### `NI.DATA.IdeaSpaceAlgorithms`

Functions: getPlayingPattern, isSceneUnique, patternCurrentPlayPosition.

### `NI.DATA.IntParameter` (a type)

Members: getMax, getMin, getValue, isBipolar, setCapacitiveMode.

### `NI.DATA.JamControllerContext` (a type)

Members: getAccentEnabledParameter, getGroupOffsetParameter, getLooperPinnedParameter, getPatternOffsetParameter, getQuickEditModeByTouchstripMode, getQuickEditModeParameter, getSceneBankParameter, getSectionBankParameter, getSoundOffsetParameter, getStepModeFollowPlayheadParameter, getStepModulationModeParameter, getTouchstripModeParameter.

### `NI.DATA.JamPreferences` (a type)

Members: getBrightProjectView, new, setBrightProjectView.

### `NI.DATA.Kick` (a type)

Members: getKickTuneParameter, new.

### `NI.DATA.LengthEvent` (a type)

Members: getLength.

### `NI.DATA.LevelStereo` (a type)

Members: new.

### `NI.DATA.LoopAlgorithms`

Functions: getSectionSongPosLoopBegin, getSectionSongPosLoopEnd.

### `NI.DATA.LoopParameter` (a type)

Members: getLoopBeginInTicks, getLoopLengthInTicks.

### `NI.DATA.Maschine` (a type)

Members: canEditTempo, checkSaveBeforeContinue, getActivationManager, getAudioExportOptions, getBrowserControllerDeferredSearch, getBusyState, getCPULevel, getDatabaseFrontend, getDialogsRegistryState, getFinishedRecordingHandler, getGenericBusyMessage, getHardwareInputManager, getHardwareInterface, getInputLevel, getJamParameterOverlay, getMaschineProcessing, getMetronome, getNSA, getNumLinks, getOnScreenOverlay, getProject, getSamplePrehear, getSamplingParameters, getScriptableOverlay, getSpeechSynthesizer, getStateCache, getTransactionManager, getTransportInfo, getWaveScrollHelper, getWorkspace, hasProjectChanged, isAnyInstanceInAutoFocusHost, isBusy, updateMidiDevices.

### `NI.DATA.MaschineAccess`

Functions: chokeAll, newProject, saveProject.

### `NI.DATA.MaschineControllerContext` (a type)

Members: getLastTouchstripValueForSound, getPageNavBankParameter, getSceneBank8, getStepPageFollowParameter, getTouchstripModeParameter, isPadStrummed, mikroMk3, setSceneBank8.

### `NI.DATA.MaschineControllerContextMikroMk3` (a type)

Members: getPluginPageIsEditingParametersParameter, new, recentProjectsFocusedItem.

### `NI.DATA.MaschineParameter` (a type)

Members: TAG_AUDIO_INPUT, TAG_AUDIO_OUTPUT, TAG_BOOL, TAG_DOUBLE, TAG_ENUM, TAG_EVENT_INPUT, TAG_EVENT_OUTPUT, TAG_FLOAT, TAG_FORWARD, TAG_INT, TAG_LOOP, TAG_NONE, TAG_PLUGIN, TAG_QUANTIZED_FLOAT, TAG_RANGE, TAG_RANGE_HELPER, TAG_SIDECHAIN_INPUT, TAG_SIZE_T, TAG_TICK, TAG_WSTRING, getAsShortString, getAsString, getDisplayName, getEncoderValue, getEncoderValueAutoWrite, getListItemAsString, getListSize, getMax, getMin, getName, getNormalizedValue, getParameter, getParameterInterface, getSectionName, getTag, getValue, getValueAsIndex, getValueString, isAssigned, isAutomatable, isBipolar, isChanged, isCurrentValueValid, isKKSAlwaysShowValue, isModulated, isParameterEqual.

### `NI.DATA.MaschinePreferences` (a type)

Members: getAutoWriteTouchMode, getCapacitiveSensitivity, getContrast, getDisplayBrightness, getLEDsBrightness, getMidiClockSyncOffset, getSensitivity, getShowPlayPositionOnTouchstrip, getVeloCurve, isMixingMainToHeadphones, new, readHardwareSettings, setAutoWriteTouchMode, setCapacitiveSensitivity, setContrast, setDisplayBrightness, setInertia, setLEDsBrightness, setMidiClockSyncOffset, setMixMainToHeadphones, setSensitivity, setShowPlayPositionOnTouchstrip, setVeloCurve, setVirtualDetentsMode, toggleAutoWriteTouchMode.

### `NI.DATA.Metronome` (a type)

Members: getAutoEnableParameter, getCountInLengthParameter, getEnabledParameter, getTimeSignatureParameter, getVolumeParameter, new.

### `NI.DATA.MidiRecall` (a type)

Members: getDeviceParameter, getMidiChannelParameter, getTriggerParameter, new.

### `NI.DATA.MidiRecallAccess`

Functions: getNumSources, getSelectedChannel, getSelectedSourceIndex, getSourceAtIndex, setPrevNextChannel, setSourceFromIndex.

### `NI.DATA.MixingLayer` (a type)

Members: getChain, getColorParameter, getDisplayName, getNameParameter, getProbabilityLockedParameter, getSwingAmountParameter.

### `NI.DATA.Mixpanel`

Functions: isMixpanelEnabled, setMixpanelEnabled.

### `NI.DATA.ModulationEditingAccess`

Functions: getModulationParamEvent, setModulationStep, setSoundModulationStep.

### `NI.DATA.ModulatorAccess`

Functions: removeModulator.

### `NI.DATA.Module` (a type)

Members: getInfo, isChanged.

### `NI.DATA.ModuleFactory`

Functions: getEffectInfoAt, getEffectInfos, getInstrumentInfoAt, getInstrumentInfos, getPerformanceFXInfo.

### `NI.DATA.ModuleInfo` (a type)

Members: ID_AUDIO, ID_AUDIOINPUT, ID_BASSSYNTH, ID_BEATDELAY, ID_CABINETEMULATION, ID_CHORDER, ID_CHORUS, ID_COMPRESSOR, ID_CYMBAL, ID_DISTORTION, ID_DSEQ, ID_EQ, ID_EVENTMONITOR, ID_FILTER, ID_FLANGER, ID_FM, ID_FREQSHIFTER, ID_GATE, ID_GRAINDELAY, ID_GRAINSTRETCH, ID_HIHAT, ID_ICEVERB, ID_KICK, ID_LIMITER, ID_LOFI, ID_MAXIMIZER, ID_METAVERB, ID_NONE, ID_PERC, ID_PERFORMANCEFX, ID_PHASER, ID_PLUGINHOST, ID_REFLEX, ID_RESOCHORD, ID_REVERB, ID_SAMPLER, ID_SATURATOR, ID_SLICER, ID_SNARE, ID_TESTTONE, ID_TOM, ID_TRANSIENTDESIGNER, TYPE_EFFECT, TYPE_INSTRUMENT, getId, getName, getType.

### `NI.DATA.ModuleInfoVector` (a type)

Members: new, size.

### `NI.DATA.NetworkAccess`

Functions: disconnectWiFi, getNumberOfVisibleWiFiNetworks, hasWiFiDevice.

### `NI.DATA.NoteEvent` (a type)

Members: getNote, isSelected, new.

### `NI.DATA.NoteEventClipboardAccess`

Functions: copySelectedNoteEvents, isClipboardEmpty, pasteNoteEvents.

### `NI.DATA.ObjectCache` (a type)

Members: isGroupEnabled, isSoundEnabled.

### `NI.DATA.ObjectVectorAccess`

Functions: addGroupToSelection, addSoundToSelection, canShiftFocusedGroup, canShiftFocusedSound, clearSelectionAndUnfocusGroup, createSound, removeGroup, removeGroupFromSelection, removeGroupResetLast, removeSlot, removeSound, removeSoundFromSelection, resetProject, resetSound, setFocusGroup, setFocusSlot, setFocusSound, setSelectionForAllSounds, shiftFocusedGroup, shiftFocusedSound.

### `NI.DATA.OnScreenOverlay` (a type)

Members: findNextSection, findPreviousSection, getBrowserSectionParameter, getVisibleParameter, hide, isBrowserVisible, isInstancesVisible, onBack, onBrowse, onEnter, onInstance, onLeftRight, onPresetPrevNext, onUpDown, onWheelEvent, setBrowserSection.

### `NI.DATA.Parameter` (a type)

Members: getName, getValueString, isChanged, isParameterEqual.

### `NI.DATA.ParameterAccess`

Functions: addLevelPanEncoderDelta, addLevelPanWheelDelta, addParameterEncoderDelta, addParameterWheelDelta, getModulatedValueNormalized, getModulationString, resetLevelPan, resetToDefault, resetToDefaultNoUndo, setBoolParameter, setBoolParameterNoUndo, setDoubleParameter, setDoubleParameterNoUndo, setEnumParameter, setEnumParameterNoUndo, setFloatParameter, setFloatParameterNoUndo, setIntParameter, setIntParameterNoUndo, setMax, setRangeParameter, setSizeTParameter, setSizeTParameterNoUndo, setTickParameter, setTickParameterNoUndo, setValues, setWStringParameter, setWStringParameterNoUndo, toggleBoolParameter, toggleBoolParameterNoUndo.

### `NI.DATA.ParameterCache` (a type)

Members: advanceFocusPage, getActualParameter, getFocusPage, getFocusParameter, getFocusParameterOwner, getFocusParameterPosition, getFocusedMacroParameterPosition, getFocusedMixingLayerPageName, getFocusedModulePage, getFocusedModuleParameter, getFocusedModuleParameterPosition, getFocusedParameter, getGenericParameter, getModulePageParameter, getNumPages, getNumPagesOfFocusParameterOwner, getNumPagesOfFocusedModule, getPageParameter, getParameterByPosition, getParameterOfFocusedMacroPage, getParameterOfFocusedModulePage, getSoundPitchParameter, getValidPageParameterValue, isAnyGroupSoundsPitchParameter, isAnyVisibleParameterChanged, isAutomated, isParameterAreaUpdateNeeded, isSongLevel, isValid.

### `NI.DATA.ParameterEvent` (a type)

Members: deltaNormalized, getParameter.

### `NI.DATA.ParameterOwner` (a type)

Members: getNumPages, getPageDisplayName, getPageName, getParameter.

### `NI.DATA.ParameterPageAccess`

Functions: anyMacrosForParameter, isMacroPageActive, setFocusPageOnGroovePageGroup, setFocusPageOnOutputPageGroup, setFocusParameterIndex, setFocusPerformFXSlot, setMacroPageActive, setOrRemoveMacroForParameter, setPageAndFocusParameterIndex.

### `NI.DATA.ParameterSnapshotsAccess`

Functions: addSnapshotBank, applyParameterSnapshot, createParameterSnapshot, createParameterSnapshotFromPad, deleteFocusParameterSnapshot, deleteParameterSnapshot, deleteParameterSnapshotFromPad, getFocusSnapshotBankIndex, hasFocusSnapshot, isFocusSnapshot, isFocusSnapshotForPad, isSnapshot, isSnapshotActiveHW, isSnapshotForPad, setSnapshotActiveHW.

### `NI.DATA.ParameterSnapshotsManager` (a type)

Members: getFocusSnapshotBankIndexParameter, getNumSnapshotBanksParameter, getSnapshotMorphDestTimeParameter, getSnapshotMorphModeParameter, getSnapshotMorphParameter, getSnapshotMorphTimeParameter.

### `NI.DATA.Patterns` (a type)

Members: empty, find, getFocusObject, getNext, getPrev, new, size.

### `NI.DATA.Perc` (a type)

Members: getPercTuneParameter, new.

### `NI.DATA.PerformanceFX` (a type)

Members: getTouchstripOnOffParameter, getTouchstripPosParameter, new.

### `NI.DATA.PluginHelper`

Functions: createPluginModule, getValidPluginDescriptor, getValidPluginDescriptorByVendor, getValidPluginDescriptorByVendorName, getValidPluginDescriptorName, getValidPluginDescriptorsByVendorSize, getValidPluginDescriptorsSize, getValidPluginFormats, getVendors.

### `NI.DATA.PluginHost` (a type)

Members: getPageParameter, getPluginPopupOpenParameter, getWindow, isChanged, isKPI, isPluginChanged, isPluginLoaded, new, supportsNKS.

### `NI.DATA.PluginParameter` (a type)

Members: isAssigned, new.

### `NI.DATA.PluginWindowAccess`

Functions: togglePluginWindow.

### `NI.DATA.ProductBase` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.DATA.Project` (a type)

Members: getCurrentProjectDisplayName, getNameParameter, new.

### `NI.DATA.ProjectAccess`

Functions: onDefaultColorsChanged.

### `NI.DATA.QuantizedFloatParameter` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.DATA.QuickBrowseAccess`

Functions: loadPrevNextPreset, restoreFocusSlotOrSampleQuickBrowse, restoreQuickBrowse, restoreQuickBrowseFromFirstSlot.

### `NI.DATA.Range` (a type)

Members: getMax, getMin, new, setMax, setMin.

### `NI.DATA.RangeHelperParameter` (a type)

Members: getAsString, getMax, getMin, getValue.

### `NI.DATA.RangeParameter` (a type)

Members: getMaxParameter, getMaxString, getMinParameter, getMinString, getRange.

### `NI.DATA.Recorder` (a type)

Members: getDetectThreshold, getDetectThresholdParameter, getDirectMonitoringParameter, getExtMonoInputsParameter, getExtStereoInputsParameter, getInternalInputsParameter, getLevel, getLevelGUIReadout, getLoopTargetParameter, getRecordingFlag, getRecordingModeParameter, getRecordingSourceParameter, getSyncLengthParameter, isRecording, isStopped, isWaiting, new.

### `NI.DATA.RecorderAccess`

Functions: getRecordingInfoString, requestCancelRecording, setInternalInputGroup, setInternalInputMaster, setTargetGroup, setTargetGroupAndPattern, toggleRecording, undoPreviousRecordingTake.

### `NI.DATA.RecorderAlgorithms`

Functions: getInternalInputGroup, hasValidMidiOutputSelected, isInputGroup, isInputMaster, isValidInternalInputGroup.

### `NI.DATA.Sample` (a type)

Members: new.

### `NI.DATA.SampleOwnerView` (a type)

Members: waveFocusFrameParameter, waveOffsetParameter, waveZoomParameter.

### `NI.DATA.SampleOwnerViewHelper`

Functions: makeFocusTakeView, makeFocusView, makeFocusZoneView.

### `NI.DATA.SamplePrehearAccess`

Functions: canPrehear, canPrehearViaPad, changeVolume, isFocusedZonePlaying, isPadPrehearTypeSelected, isPrehearTypeSelected, playLastDatabaseBrowserSelection, playSample, prehearViaPad, shouldShowPrehearWidget, stop.

### `NI.DATA.SampleSlice` (a type)

Members: getEndFrame, getStartFrame, new.

### `NI.DATA.SampleSliceContainer` (a type)

Members: getAnalysisState, getAutoBpmParameter, getBpmModeParameter, getDensityParameter, getFocusSliceFrameRange, getFocusSliceIndex, getFocusSliceRange, getGridNoteLengthParameter, getInProgressParameter, getManualBpmParameter, getNumSlices, getSliceByIndex, getSliceModeParameter, getSplitCountParameter, getZeroCrossingParameter, isFocusSliceChanged.

### `NI.DATA.Sampler` (a type)

Members: getTuneParameter, getZoneEditorScrollXParameter, getZoneEditorScrollYParameter, getZoneEditorZoomXParameter, getZones, new.

### `NI.DATA.SamplerAccess`

Functions: applySingleSliceToSound, applySlicingToGroup, applySlicingToSound, cycleZoneSelection, loadIntoNewZone, removeZone, setFocusZoneByNote.

### `NI.DATA.SamplingParameterPage` (a type)

Members: getFocusedParameter, getNumParameters, getPageName, getParameter, getParameterFocus, getParameters, isDisabledWhenRecording.

### `NI.DATA.SamplingParameterPageVector` (a type)

Members: getFocusPage, getFocusPageIndex, getNumPages, new.

### `NI.DATA.SamplingParameters` (a type)

Members: getPagesForTab, new.

### `NI.DATA.SamplingParametersAccess`

Functions: focusNextParameter, focusPageOffset, focusPrevParameter, setFocusPage, showTimeStretchSettings.

### `NI.DATA.ScaleEngine` (a type)

Members: getActiveParameter, getChordModeIsChordSet, getChordModeIsUserChord, getChordModeParameter, getChordPositionParameter, getChordScreenChordModeParameter, getChordSetChordName, getChordTypeAutomationParameter, getChordTypeChromaticParameter, getCurrentChordTypeParameter, getCurrentRootNoteNameKK, getCurrentScaleSize, getKeyModeParameter, getNoteName, getParameterByPosition, getRootNoteName, getRootNoteParameter, getScaleBankParameter, getScaleParameter, getUserChordName, getUserChordSetIndexParameter, isGuideKeyMode, isHarmonizerChordMode, new, selectedUserChordContainsNote, selectedUserChordIndex, userChordContainsAnyNotes.

### `NI.DATA.Scene` (a type)

Members: getColorParameter, getLongestPatternLength, getNameParameter, getSceneTempoActiveParameter, getTempoParameter, new.

### `NI.DATA.SceneAccess`

Functions: clearScene, getPattern, removePattern, setSceneColor.

### `NI.DATA.Scenes` (a type)

Members: at, calcIndex, getFocusObject, isSortOrderChanged, new, size.

### `NI.DATA.ScrollingAccess`

Functions: scrollArrangerTimeHW, scrollClipEditorHW, scrollPatternEditorTimeHW, scrollPianorollHW.

### `NI.DATA.Section` (a type)

Members: getAutoLengthParameter, getScene, new.

### `NI.DATA.SectionAccess`

Functions: incrementFocusSectionLength, removePattern, setAutoLength, shiftSceneOfSection.

### `NI.DATA.SectionAlgorithms`

Functions: getColor, getName.

### `NI.DATA.Sections` (a type)

Members: empty, find, getFocusObject, getNext, getPrev, new, size.

### `NI.DATA.SelectionAccess`

Functions: deselectAllEvents, selectAllEvents, selectEvents.

### `NI.DATA.Sequence` (a type)

Members: empty, getFocusEvent, getLength, isChanged, new, size.

### `NI.DATA.SequenceAlgorithms`

Functions: getFirstSelectedNoteEventInRangeLength, getFirstSelectedNoteEventInRangeTime, getLastSelectedNoteEventInRangeLength, getLastSelectedNoteEventInRangeTime, getMaxSelectedNoteEventEndPosInRange, getNumSelectedAudioEventsInRange, getNumSelectedNoteEventsInRange, getSelectedNoteEventIndexInRange, hasSelectedNoteAtRangeEnd, invalidTick.

### `NI.DATA.Sequences` (a type)

Members: isSizeChanged, new.

### `NI.DATA.SideChainInputParameter` (a type)

Members: getListItemAsString, getListSize, getValueAsIndex, isCurrentValueValid.

### `NI.DATA.SizeTParameter` (a type)

Members: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar.

### `NI.DATA.Slot` (a type)

Members: getActiveParameter, getBankName, getBankResourceLocator, getModule, getPluginHost, getResourceLocator, getSoundInfoName, getVendor, hasPerformFX, isModuleChanged, new.

### `NI.DATA.SlotAlgorithms`

Functions: getDisplayName, getSampleOrPresetName.

### `NI.DATA.Slots` (a type)

Members: at, calcIndex, empty, getFocusObject, isFocusObjectChanged, new, size.

### `NI.DATA.Snare` (a type)

Members: getSnareTuneParameter, new.

### `NI.DATA.Song` (a type)

Members: getAccentVelocityJamParameter, getArrangeGridParameter, getArrangeGridSnapParameter, getArrangerOffsetParameter, getArrangerOffsetParameterHW, getArrangerState, getArrangerZoomParameter, getArrangerZoomParameterHW, getClipEditorOffsetParameter, getClipEditorOffsetParameterHW, getClipEditorZoomParameter, getClipEditorZoomParameterHW, getColorParameter, getCueLevel, getCueLevelParameter, getDefaultVelocityJamParameter, getDenominatorParameter, getFixedVelocityParameter, getFocusEntityParameter, getFocusSceneBankIndexParameter, getFocusSectionBankIndexParameter, getFunctionalBlocksVisibleMixerParameter, getGroups, getHWNoteRepeatLockedParameter, getIdeaSpacePlayingScene, getLevel, getLevelParameter, getLevelTab, getLoopParameter, getNoteForPad, getNoteToString, getNumPatternBanksParameter, getNumSectionBanksParameter, getNumeratorParameter, getPadVelocityModeParameter, getParameterSnapshotsManager, getPatternEditorFocusOffsetParameterHW, getPatternEditorNudgeSnapParameter, getPatternEditorOffsetParameter, getPatternEditorSnapEnabledParameter, getPatternEditorSnapInTicks, getPatternEditorSnapParameter, getPatternEditorZoomParameter, getPatternLengthQuickParameter, getPerformGridParameter, getPerformRetrigParameter, getRecorder, getSceneRecall, getScenes, getSectionRecall, getSections, getSnapshotRecall, getSongLength, getSoundsVisibleMixerParameter, getStepModeFixedVelocityEnabledParameter, getTempoParameter, getTickPositionToString, getTickToString, getTicksPerBar, getTicksPerBeat, isLevelTabChanged, isSongLengthChanged, new.

### `NI.DATA.SongAccess`

Functions: addPatternBank, addSectionBank, canShiftFocusedSection, convertLoopToClips, convertSectionToClips, createEmptySection, createGroup, createSectionWithScene, deletePatternBank, duplicateGroup, duplicateSection, duplicateSectionReplace, enterTimeline, focusIdeas, focusSection, focusSongTimeline, isArpRepeatLocked, isMuteExclusive, isPatternBankEmptyInAllGroups, loadPerformanceFX, makeSectionSceneUnique, prehearUserChord, removeSection, removeSectionBank, setAllGroupsSelected, setArpRepeatLockState, setFocusGroup, setLevelTab, setMuteAllGroups, setMuteExclusive, setPadVelocityMode, shiftFocusedSection, shiftGroupFocus, shiftSectionFocus, swapFocusedSection, toggleIdeasView, triggerScrollToFocusClip.

### `NI.DATA.SongAlgorithms`

Functions: canConvertLoopToClips, canConvertSectionToClips, findFirstSectionWithScene, getFirstSectionKeyFromScene, getLastSectionEnd, getSectionFromSectionPosition, getSectionKeyFromSectionPosition, getSectionLength, hasPrevNextGroup, isGrooveVariationOrGenerationPageActive, isIdeaSpaceFocused, isIdeaSpacePlaying, isSceneShared, isSectionPartOfLoop, isSectionUnique, scenePlayPositionInIdeaSpace.

### `NI.DATA.Songs` (a type)

Members: getFocusObject, getSongByIndex, new, size.

### `NI.DATA.Sound` (a type)

Members: getAudioModule, getAux1LevelParameter, getAux2LevelParameter, getBaseKeyParameter, getChokeGroupParameter, getChokeModeParameter, getColorParameter, getCueEnabledParameter, getHeadRoom, getInputGainParameter, getInputParameter, getIsCustomNameParameter, getKeySwitchNote, getLevel, getLevelNoDecay, getLevelParameter, getLinkGroupParameter, getLinkModeParameter, getMuteAudioParameter, getMuteParameter, getNoteName, getPanParameter, getPianorollOffsetYParameter, getPianorollOffsetYParameterHW, getPianorollZoomYParameter, getSampler, getSequences, getVelocityJamParameter, isKeySwitch, new.

### `NI.DATA.SoundAccess`

Functions: applyVariation, generateSequence, loadAndFocusTake, removeTake, setSoundColor, setStereoInput.

### `NI.DATA.SoundAlgorithms`

Functions: getTakes, hasAudioModuleInLoopMode, hasLocationIssues, hasVariationToApply.

### `NI.DATA.Sounds` (a type)

Members: at, calcIndex, getFocusObject, isInSelection, isSelectionChanged, new, size.

### `NI.DATA.SpeechSynthesizer` (a type)

Members: cancelScheduledMessage, getEnabled, new, scheduleMessage.

### `NI.DATA.StateCache` (a type)

Members: getObjectCache, getParameterCache, isCurrentProjectChanged, isFocusChainChanged, isFocusGroupChanged, isFocusModuleChanged, isFocusPatternChanged, isFocusPatternNameChanged, isFocusSampleChanged, isFocusSceneChanged, isFocusSceneNameChanged, isFocusSectionChanged, isFocusSectionSceneNameChanged, isFocusSlotChanged, isFocusSongChanged, isFocusSoundChanged, isFocusSoundNameChanged, isFocusZoneChanged, isGroupsChanged, isMixingLayerChanged, isNoteOn, isPatternsChanged, isProjectChanged, isScenesChanged, isSoundsChanged, playPositionStepEditor.

### `NI.DATA.StateHelper`

Functions: canAddPerformanceFX, getFocusAudioModule, getFocusChain, getFocusChainSlots, getFocusClipEvent, getFocusEventPattern, getFocusGroup, getFocusGroupIndex, getFocusMixingLayer, getFocusModule, getFocusPatternActiveRangeBegin, getFocusPatternActiveRangeEnd, getFocusPatternLength, getFocusRecorder, getFocusSample, getFocusSampleLength, getFocusSampleLengthAsString, getFocusSampler, getFocusScene, getFocusSection, getFocusSlot, getFocusSlotIndex, getFocusSong, getFocusSound, getFocusSoundIndex, getFocusSoundSequence, getFocusTransactionSample, getFocusZone, getIsBaseKeyMultiSelection, getIsChokeGroupMultiSelection, getIsChokeModeMultiSelection, getIsLinkGroupMultiSelection, getIsLinkModeMultiSelection, getPatternEditorOffsetParameter, getPatternEditorZoomParameter, getSceneOfFocusSection, getSongOverviewLength, isIdeaSpaceFocused, isSongEntityFocused, isSoundColorMultiSelection.

### `NI.DATA.TM::Transaction` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.DATA.TM::TransactionManager` (a type)

Members: canRedo, canRedoMarker, canUndo, canUndoMarker, finishTransactionSequence, new, redoTransaction, redoTransactionMarker, undoTransaction, undoTransactionMarker.

### `NI.DATA.TM::TransactionObjectContainer` (a type)

Members: getTypeId.

### `NI.DATA.Take` (a type)

Members: getName, getOffsetParameter, getSample, getTransactionSample, getZoomFactorParameter, new.

### `NI.DATA.Takes` (a type)

Members: at, calcIndex, getFocusObject, new, size.

### `NI.DATA.TickParameter` (a type)

Members: getMax, getMin, getNormalizedValue, getNumSteps, getValue, isBipolar.

### `NI.DATA.TimeStretchParameters` (a type)

Members: areParametersInRange.

### `NI.DATA.TimedEvent` (a type)

Members: getEvent, getTime, new.

### `NI.DATA.Tom` (a type)

Members: getTomTuneParameter, new.

### `NI.DATA.TransactionSample` (a type)

Members: getFileLocation, getSliceContainer, new.

### `NI.DATA.TransactionSampleAccess`

Functions: moveSliceEnd, moveSliceStart, removeAllSlices, removeSliceMarker, setFocusSliceByIndex, sliceNoUndo, sliceReset, splitSlice, updateAnalysisProgress.

### `NI.DATA.TransactionSampleAlgorithms`

Functions: getName.

### `NI.DATA.TransportAccess`

Functions: calcPatternPosition, canControlTransport, getPlayPosition, getPlayingSection, isLoopActive, isSceneTempoAvailable, isSectionLoopActive, jumpToSpace, moveLoopBeginFromHW, moveLoopEndFromHW, moveLoopFromHW, nudgeTransportPosition, restartTransport, setLoop, setLoopBySectionSongPosition, setLoopToWholeSong, setPlayPosition, setSceneLoopActive, startEventRecording, stopEventRecording, stopReplaceRecording, toggleLoop, togglePlay, toggleSceneLoop.

### `NI.DATA.UserChordAccess`

Functions: addNoteToSelectedUserChord, deleteSelectedUserChord, moveSelectedChord, removeNoteFromSelectedUserChord, selectUserChordInCurrentSet.

### `NI.DATA.WORKSPACE`

Functions: createPatternIfNeeded, getAccessibilityEnabled, getAccessibilitySpeakPreset, getAccessibilityTrainingMode, getFirstSamplingTab, getLastSamplingTab, getPluginPreferencesChanged, getSamplingTab, isAutoWriteEnabledFromHW, isAutoWriteEnabledFromHWModel, isAutoWriteEnabledFromKompleteKontrol, resetKeyboardPadViewRoot, setAccessibilityEnabled, setAccessibilitySpeakPreset, setAccessibilityTrainingMode, setAutoWriteEnabled, setAutoWriteEnabledKompleteKontrol, setSamplingTab, toggleAutoWriteEnabledKompleteKontrol.

### `NI.DATA.WStringParameter` (a type)

Members: getValue.

### `NI.DATA.Workspace` (a type)

Members: FOCUS_SOUND_ON_PAD_EVENT_ON_TRIGGER, FOCUS_SOUND_ON_PAD_EVENT_PINNED, PATTERN_EDITOR_VERTICAL_ZOOM_TIMES_ONE, PATTERN_EDITOR_VERTICAL_ZOOM_TIMES_TWO, SLICER_APPLYMODE_NEW_PATTERN, SLICER_APPLYMODE_NO_PATTERN, SLICER_APPLYMODE_REPLACE_PATTERN, getAddSampleToMapParameter, getAirplaneModeParameter, getAudioMidiSettingsChangedParameter, getAutoSaveParameter, getAutoSnapParameter, getAutoWritePinnedParameter, getBrowserVisibleParameter, getCountInRecordingParameter, getCoverageActiveParameter, getDatabaseScanInProgressParameter, getDuplicateGroupWithPatternsParameter, getDuplicateSoundWithEventsParameter, getDuplicateWithPatternsParameter, getFocusSoundOnPadEventParameter, getFollowPlayPositionParameter, getGroupPanelLowerAreaVisibleParameter, getHWInsertModeParameter, getHWLevelMeterSourceParameter, getHWSelectModeParameter, getHardwareSettingsChangedParameter, getIsomorphicDirectionParameter, getIsomorphicKeyboardLayoutParameter, getIsomorphicTypeParameter, getJamOSOTypeParameter, getKKPerformPageParameter, getKeyboardLayoutParameter, getLinkEnabledParameter, getLinkSceneOnDuplicateParameter, getLinkStartStopSyncEnabledParameter, getLoadGroupWithPatternParameter, getLoadGroupWithSoundRoutingParameter, getMixerCueVisibleParameter, getMixerVisibleParameter, getModuleFocusParameter, getModulePageParameter, getModulesVisibleParameter, getPageGroupParameter, getPageNavModeParameter, getPlayPadsInNotesModeEnabledParameter, getPlayingParameter, getPrehearEnabledParameter, getPrehearLevelParameter, getQuantizeModeParameter, getRandomizeApplyParameter, getRandomizeNoteDistributionParameter, getRandomizeNoteLengthDistributionParameter, getRandomizeNoteLengthParameter, getRandomizeNoteProbabilityParameter, getRandomizeNoteRangeParameter, getRandomizeNotesCountDistributionParameter, getRandomizeNumNotesInStepParameter, getRandomizeTimingParameter, getRandomizeTypeParameter, getRandomizeVelocityRangeParameter, getRecHistOnPadsParameter, getRecordingParameter, getReplaceRecordingParameter, getSamplingSliceToMonoParameter, getSamplingTabParameter, getSelectMultiParameter, getSlicerApplyModeParameter, getSyncNoteEventsRangeParameter, getWiFiIPParameter, getWiFiSSIDParameter, getWiFiStatusParameter, getZoneWaveVisibleParameter, new, saveModulesVisibleState, savePageGroupState.

### `NI.DATA.Zone` (a type)

Members: getLoopActiveParameter, getLoopRangeParameter, getName, getOffsetParameter, getPlayRangeParameter, getSample, getSelectionRangeParameter, getTimeStretchParameters, getTimeStretchVisibleParameter, getTransactionSample, getZoomFactorParameter, new.

### `NI.DATA.ZoneAccess`

Functions: findAndSetLoopPoints.

### `NI.DATA.Zones` (a type)

Members: calcIndex, getFocusObject, new, size.

## NI.DB3

### `NI.DB3`

Constants: FILE_TYPE_EFFECT, FILE_TYPE_GROUP, FILE_TYPE_INSTRUMENT, FILE_TYPE_LOOP_SAMPLE, FILE_TYPE_ONESHOT_SAMPLE, FILE_TYPE_PROJECT, FILE_TYPE_SOUND, MODEL_ATTRIBUTES, MODEL_BANKCHAIN, MODEL_BROWSER, MODEL_PRODUCTS, MODEL_RESULTS.

### `NI.DB3.AttributesModel` (a type)

Members: ATTRIBUTE_COLUMN_MODE, ATTRIBUTE_COLUMN_SUBTYPE, ATTRIBUTE_COLUMN_TYPE, ATTRIBUTE_COLUMN__FIRST, ATTRIBUTE_COLUMN__LAST, ATTRIBUTE_COLUMN__SIZE, getActiveAttributeCount, getActiveAttributeName, getActiveIndexOfFocusAttribute, getAttributeCount, getAttributeName, getAttributeSelectionCount, getFocusAttribute.

### `NI.DB3.BankChainData` (a type)

Members: getName, getProduct, new.

### `NI.DB3.BankChainModel` (a type)

Members: BANK_CHAIN_ENTRY_1, BANK_CHAIN_ENTRY_2, BANK_CHAIN_ENTRY_3, BANK_CHAIN_ENTRY__SIZE, getSelectedSlotItem, getSelection, getSlotItemCount, getSlotItemName, getSlotItemVendor, hasSelectedSlotItemChildren.

### `NI.DB3.BrowserController` (a type)

Members: SOURCE_AUTOLOAD, SOURCE_DEFAULT, SOURCE_GUI, SOURCE_OSO, changeResultListFocus, deleteResultListSelectionItems, hasJob, loadSelectedResultListItem, selectPrevOrNextVisibleFileType, setAttributeSingleSelection, setBankChainSelection, setFileTypeSelection, setProductsOrder, setResultListSingleSelection, setSearchString, setUserMode, toggleFavorite, toggleFavoritesFilter.

### `NI.DB3.BrowserModel` (a type)

Members: getAttributesModel, getBankChainModel, getFileTypeSelection, getProductGroupSelection, getProductModel, getResultListModel, getSearchString, getSelectedFileType, getUserMode, getVisibleFileTypeNames, hasNextVisibleFileType, hasPreviousVisibleFileType, isFavoritesFilterEnabled, isFileTypeSetStateFlag, isSearchDoneSetStateFlag, isSearchStringSetStateFlag, isUserModeSetStateFlag.

### `NI.DB3.ContentPathDesc` (a type)

Members: getAlias, getPath, new.

### `NI.DB3.Frontend` (a type)

Members: getBrowserController, getBrowserModel, removeContentPath.

### `NI.DB3.Product` (a type)

Members: new.

### `NI.DB3.ProductModel` (a type)

Members: BY_CATEGORY, BY_VENDOR, SORT_ORDER__SIZE, all, areProductsGrouped, getNextProduct, getNumProductGroups, getProductGroupIndexFromName, getProductGroupNameFromIndex, getProductGroupSize, getProductVendorizedNameByIndex, getSortOrder.

### `NI.DB3.ResultListModel` (a type)

Members: getFocusItem, getItemCount, getItemName, getItemPath, getSelectionCount, isItemFavorite, isItemSelected.

### `NI.DB3.filetypes`

Functions: getFileTypeName.

## NI.EventScriptHelper

### `NI.EventScriptHelper`

Functions: createNoteEvent.

## NI.FEATURE

### `NI.FEATURE`

Constants: [1] = "DEV_TOOLS", [2] = false.

## NI.GUI

### `NI.GUI`

Functions: connectButtonClick, connectVector, connectVectorItemLength, createBar, createPaneWithRootBar, enableAbbreviationModeForButton, enableAbbreviationModeForLabel, enableAbbreviationModeUseDictionary, enableCropModeForButton, enableCropModeForLabel, enableCropModeInitialForLabel, getStackTop, insertAnimation, insertArrangerHeader, insertArrangerPanel, insertBar, insertButton, insertClipEditor, insertColumnFileBrowser, insertCredits, insertEventPatternEditor, insertExternalVolumesList, insertHWContentPathsList, insertHWSettingsCategoryList, insertHWSettingsLibrary, insertHWSettingsLibraryController, insertHWSettingsSystemUpdate, insertHWSettingsSystemUpdateController, insertHardwarePatternGrid, insertHardwarePatternGuide, insertIdeaSpace, insertLabel, insertLabelVector, insertLevelMeter, insertLinkPhaseMeter, insertLinkStatus, insertMasterLevelMeter, insertMixerBarVector, insertMultilineLabel, insertMultilineTextEdit, insertPage, insertPianorollKeyboard, insertPictureBar, insertPluginItemVector, insertProductRowVector, insertProgressBar, insertRecordWaveEditor, insertRecordingHistory, insertResultListItemVector, insertResultListItemWidget, insertSampleOwnerWaveEditor, insertSceneBGWidget, insertScrollbar, insertSliceWaveEditor, insertSongTimeline, insertStack, insertTagBrowser, insertVersionsDisplay, insertWiFiList, insertZoneMapEditor.

Constants: ALIGN_WIDGET_DOWN, ALIGN_WIDGET_LEFT, ALIGN_WIDGET_RIGHT, ALIGN_WIDGET_UP.

### `NI.GUI.Animation` (a type)

Members: new, style.

### `NI.GUI.ArrangerHeader` (a type)

Members: setHWScreen, setMonochrome, setSceneBGWidget, style.

### `NI.GUI.ArrangerPanel` (a type)

Members: getTimeGrid, resetViewport, setArrangerViewport, setClipEditorViewport, setHWScreen, setStyle.

### `NI.GUI.ArrangerTrack` (a type)

Members: style.

### `NI.GUI.Bar` (a type)

Members: new, resetStyleLengthByExtent, setFlex, setPaletteColorIndex, style, styleBreadthBestFit, styleBreadthMax, styleBreathBestFitAndLengthByExtent, styleBreathMaxAndLengthByExtent, styleLengthByExtent.

### `NI.GUI.Button` (a type)

Members: new, style.

### `NI.GUI.ChainFileCommands` (a type)

Members: canSave, new, saveSlotAs.

### `NI.GUI.ClipEditor` (a type)

Members: getTimeGrid.

### `NI.GUI.ClipEditorBase` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.ColumnFileBrowser` (a type)

Members: canGoToParent, canGoToSelectedItem, getSelectedItem, goToDirectory, goToParent, goToRoot, goToSelectedItem, hasValidSelectedItem, new, resetCwdLabel, resetItemCountLabel, selectPrevNextItem, setCwdLabel, setDirectoriesOnly, setIgnoredPaths, setItemCountLabel, setTypeFilter.

### `NI.GUI.Credits` (a type)

Members: getScrollbar, new.

### `NI.GUI.DialogAccess`

Functions: openAddUserContentPathDialog, openAudioExport, openExpandYourSoundDialog, openLearnMaschineDialog, openLegalLicensesDialog, openOkCancelDialog, openOkDialog, openPowerDialog, openSampleRenameDialog, openTextInput, openTryAgainCancelDialog, openWarningPluginUpdateDialog, openWarningSystemUpdateDialog, openWarningSystemUpdateReadyDialog.

### `NI.GUI.DialogsRegistryState` (a type)

Members: getSystemUpdateDialogDismissedParameter, new.

### `NI.GUI.Dragger` (a type)

Members: new, setPaletteColorIndex, setValueFloat.

### `NI.GUI.EventPatternEditor` (a type)

Members: getPianoroll, getTimeGrid, getVector, setHWCompactVelocityLayout, setHWScreen, setHWStepDisplayProbability, setKompleteKeyboardScreen, setOverviewSource, setUseGlobalFollow, updateOverviewTimeGrid.

### `NI.GUI.EventPatternEditorGridVector` (a type)

Members: new, setFocusItem.

### `NI.GUI.ExternalVolumesList` (a type)

Members: ejectSelectedVolume, formatSelectedVolume, getRowCount, selectPrevNextItem, updateVolumeList.

### `NI.GUI.FileBrowserDialogDescriptor` (a type)

Members: ButtonOkText, IgnoredPaths, IsDirectoriesOnly, LeftScreenAttribute, StartPath, Title, TypeFilter.

### `NI.GUI.FileBrowserEntry` (a type)

Members: getName, getPath, new.

### `NI.GUI.GroupFileCommands`

Functions: saveFocusSoundAs, saveFocusSoundAsWithSamples, saveFocusSoundWithCurrentName.

### `NI.GUI.HWContentPathsList` (a type)

Members: getNumItems, getSelectedItem, getSelectedItemName, refreshContentPaths, selectPrevNextItem.

### `NI.GUI.HWLinkPhaseMeter` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.HWLinkStatus` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.HWSettingsCategoryList` (a type)

Members: addCategory, new, setSelected, setSystemUpdateAvailable, style.

### `NI.GUI.HWSettingsLibrary` (a type)

Members: getNumItems, getProductListTitle, getProductListTitles, getSelectedItemName, hasProducts, isInErrorState, isNotLoggedIn, isShowingMessage, selectPrevNextItem.

### `NI.GUI.HWSettingsLibraryAlgorithms`

Functions: selectedItemInErrorState, selectedItemInstallable, selectedItemUpdatable.

### `NI.GUI.HWSettingsLibraryController` (a type)

Members: cancel, doAction, refreshProductList, selectPrevNextProductList, showInstallableProducts, showInstalledProducts, showUpdatableProducts.

### `NI.GUI.HWSettingsSystemUpdate` (a type)

Members: hasUpdates, isInErrorState, isNotLoggedIn, isShiftPressed, setShiftPressed.

### `NI.GUI.HWSettingsSystemUpdateController` (a type)

Members: cancel, doAction, refreshProductList.

### `NI.GUI.HWVersionsDisplayer` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.HardwarePatternBase` (a type)

Members: getAutoFocusSegment, getFocusedSegment, getNumSegments, setAutoFocusSegment, setFocusedSegment, style, update.

### `NI.GUI.HardwarePatternGrid` (a type)

Members: setShowProbability.

### `NI.GUI.HardwarePatternGuide` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.IdeaSpace` (a type)

Members: setGroupOffset, setHardwareMode, setSceneOffset.

### `NI.GUI.Label` (a type)

Members: new, style.

### `NI.GUI.LabelVector` (a type)

Members: getBar, getFocusItem, getItemOffset, getNumFullyVisibleItems, getScrollbar, getWidgetAt, new, setFocusItem, setItemOffset, shiftFocusItem, style.

### `NI.GUI.LevelMeter` (a type)

Members: new, resetPeak, setPaletteColorIndex, setValue.

### `NI.GUI.Margin` (a type)

Members: getBottom, getHeight, getLeft, getRight, getTop, getWidth, new.

### `NI.GUI.MasterLevelMeter` (a type)

Members: new, setLevels, setPaletteColorIndex, setPeakHoldAndDeclineInterval, setSliderVisible, setVolume, style, styleBreadthBestFit.

### `NI.GUI.MenuHelper`

Functions: getSceneNames.

### `NI.GUI.MixerBar` (a type)

Members: getControlBar, getCueIcon, getHeadRoom, getHeader, getIsClipping, getLeftMeter, getNameLong, getNameShort, getPanArrow, getPanIndicator, getRightMeter, getSeparator, getSlotIcon, getValueLabel, getVolumeArrow, new, setIsClipping, setPanControlToValue, setVolumeControlToValue.

### `NI.GUI.MixerBarVector` (a type)

Members: getItemOffset, getScrollbar, getWidgetAt, isMoving, new, setFocusItem, setItemOffset, shiftFocusItem, style.

### `NI.GUI.MixerLevelMeter` (a type)

Members: new, resetPeak, setAttribute, setLevels, setPaletteColorIndex, setPeakHoldAndDeclineInterval.

### `NI.GUI.MultilineLabel` (a type)

Members: new.

### `NI.GUI.MultilineText` (a type)

Members: setText, style.

### `NI.GUI.MultilineTextEdit` (a type)

Members: getScrollbar, new, setAttribute, setEnabled, setPaletteColorIndex, setSelected, setText, style.

### `NI.GUI.Pane` (a type)

Members: getRoot, new.

### `NI.GUI.ParameterWidgetHelper`

Functions: getParameterName, getValueString, getValueUnitPair, isNumericParameter.

### `NI.GUI.PianorollKeyboardWidget` (a type)

Members: setHWScalingY, setHWScreen.

### `NI.GUI.PictureBar` (a type)

Members: new, resetBGColor, resetPicture, setBGColor, setPicture, showPicture.

### `NI.GUI.PluginItem` (a type)

Members: getNameLabel, getPicture, getPictureFrame, getTypeLabel, new.

### `NI.GUI.PluginItemVector` (a type)

Members: getItemOffset, getScrollbar, getWidgetAt, new, setFocusItem, setItemOffset, shiftFocusItem, style.

### `NI.GUI.ProductRow` (a type)

Members: getBar, getIcon, getLabel, new.

### `NI.GUI.ProductRowVector` (a type)

Members: getItemOffset, getScrollbar, getWidgetAt, isMoving, new, setFocusItem, setItemOffset, shiftFocusItem, style.

### `NI.GUI.ProgressBar` (a type)

Members: PROGRESS_INDEFINITE, PROGRESS_NORMAL, addValue, getMaxValue, getValue, isHorizontal, new, setHorizontal, setMaxValue, setValue, style.

### `NI.GUI.ProgressDialogDescriptor` (a type)

Members: Text, Title, Value.

### `NI.GUI.ProjectFileCommands`

Functions: saveProjectAs, saveProjectAsWithSamples, saveProjectWithCurrentName.

### `NI.GUI.RecorderWaveEditor` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.RecordingHistory` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.GUI.ResultList` (a type)

Members: getNumFullyVisibleItems, getScrollbar, new, setItemOffset, style.

### `NI.GUI.ResultListItem` (a type)

Members: getTextLabel, new, setFavorite, setSelected, setText, style.

### `NI.GUI.SampleOwnerWaveEditor` (a type)

Members: setSelectionMarkerVisible.

### `NI.GUI.SceneBGWidget` (a type)

Members: new, style.

### `NI.GUI.Scrollbar` (a type)

Members: addValue, getValue, new, setAutohide, setCanDormantState, setRange, setShowIncDecButtons, setValue, style.

### `NI.GUI.ScrollbarExt` (a type)

Members: new.

### `NI.GUI.SlicingWaveEditor` (a type)

Members: refreshSlices, setAlwaysShowFocusSlice.

### `NI.GUI.SongFileCommands`

Functions: saveFocusGroupAs, saveFocusGroupAsWithSamples, saveFocusGroupWithCurrentName.

### `NI.GUI.SongTimeline` (a type)

Members: setHWScreen, setMonochrome, style.

### `NI.GUI.Stack` (a type)

Members: getTopIndex, new, setTop, setTopIndex, style.

### `NI.GUI.TagBrowser` (a type)

Members: refresh, setFocusAttribute, setShowModes, style.

### `NI.GUI.TextInputDialogDescriptor` (a type)

Members: KeyboardMode, KeyboardType, LeftScreenAttribute, Prefill, Title.

### `NI.GUI.TextPanelButton` (a type)

Members: getText, setAutoResize, setPaletteColorIndex, setText.

### `NI.GUI.TextPanelLabel` (a type)

Members: doesTextFit, getText, setAutoResize, setPaletteColorIndex, setText.

### `NI.GUI.TimeGrid` (a type)

Members: calcTicksForPixels, getEnd, getPlayPosition, getStart, getTicksPerPixelUnscaled, isPlayInfoValid, setFirstVisibleTick, setMinBeatWidth, setMinSnapWidth, setPixelPerQuarter, setScale.

### `NI.GUI.TimeGridHelper` (a type)

Members: advancePlayhead, invalidatePlayRangeForClipEditor, invalidatePlayRangeForClipHeader, invalidatePlayRangeForTimeline.

### `NI.GUI.WaveEditorBar` (a type)

Members: getFramesPerPixel, setHWOverview, setHWWidget, setStereo, showScrollbar, showTimeline.

### `NI.GUI.WaveScrollHelper` (a type)

Members: setWidget.

### `NI.GUI.WiFiList` (a type)

Members: connectToSelectedWiFi, getRowCount, getSelectedItem, refreshWiFiNetworks, selectPrevNextItem, setSelected.

### `NI.GUI.Widget` (a type)

Members: forceAlign, getAttribute, getColorFromPalette, getColorProperty, getFloatProperty, getHeight, getId, getInnerHeight, getInnerWidth, getIntProperty, getMargin, getOuterMargin, getStringProperty, getStringWidth, getStyle, getWidth, insertChild, isActive, isEnabled, isSelected, isVisible, setActive, setAlign, setAttribute, setEnabled, setHeight, setInvalid, setNoAlign, setPos, setSelected, setStyle, setTimer, setVisible, setWidth.

### `NI.GUI.ZoneMapEditor` (a type)

Members: setHWScreen.

## NI.HOSTING

### `NI.HOSTING.PluginDescriptor` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HOSTING.PluginFilter`

Constants: SKIP_NONE, SKIP_NOT_AUv2_PLUGINS, SKIP_NOT_EFFECT_PLUGINS, SKIP_NOT_SYNTH_PLUGINS, SKIP_NOT_THIRD_PARTY_PLUGINS, SKIP_NOT_VST2_PLUGINS, SKIP_NOT_VST3_PLUGINS, SKIP_THIRD_PARTY_PLUGINS.

## NI.HW

### `NI.HW`

Functions: getArpeggiatorActiveParameter, getJamPreferences, getMaschinePreferences, getScaleEngineActiveParameter, getScaleEngineKeyModeParameter, isQuickEditEnabled.

Constants: BUSY_DIALOG, BUSY_LOADING, BUSY_NONE, BUSY_PRESETS, BUSY_SEE_SW, BUSY_TYPE_APPLYING_NATIVEOS_UPDATES, BUSY_TYPE_SCANNING_FOR_NATIVEOS_UPDATES, BUTTON_ALL, BUTTON_ARRANGE, BUTTON_AUTO_WRITE, BUTTON_BACK, BUTTON_BROWSE, BUTTON_CAP_1, BUTTON_CAP_2, BUTTON_CAP_3, BUTTON_CAP_4, BUTTON_CAP_5, BUTTON_CAP_6, BUTTON_CAP_7, BUTTON_CAP_8, BUTTON_CHANNEL, BUTTON_CHORDS, BUTTON_CONTROL, BUTTON_DC_IN_DETECT, BUTTON_DUPLICATE, BUTTON_EDIT_CLEAR, BUTTON_EDIT_COPY, BUTTON_EDIT_NOTE, BUTTON_EDIT_NUDGE, BUTTON_EDIT_PASTE, BUTTON_EDIT_QUANTIZE, BUTTON_EDIT_REDO, BUTTON_EDIT_UNDO, BUTTON_ENTER, BUTTON_EVENTS, BUTTON_F1, BUTTON_F2, BUTTON_F3, BUTTON_FILE, BUTTON_FIX_VELOCITY, BUTTON_FOLLOW, BUTTON_FOOT1_DETECT, BUTTON_FOOT1_RING, BUTTON_FOOT1_TIP, BUTTON_FOOT2_DETECT, BUTTON_FOOT2_RING, BUTTON_FOOT2_TIP, BUTTON_GROUP, BUTTON_GROUP_A, BUTTON_GROUP_B, BUTTON_GROUP_C, BUTTON_GROUP_D, BUTTON_GROUP_E, BUTTON_GROUP_F, BUTTON_GROUP_G, BUTTON_GROUP_H, BUTTON_KEYBOARD, BUTTON_LEFT, BUTTON_LEVEL_CUE, BUTTON_LEVEL_GROUP, BUTTON_LEVEL_IN1, BUTTON_LEVEL_IN2, BUTTON_LEVEL_IN3, BUTTON_LEVEL_IN4, BUTTON_LEVEL_MASTER, BUTTON_LEVEL_SOUND, BUTTON_LOCK, BUTTON_MACRO, BUTTON_MAIN, BUTTON_MASCHINE, BUTTON_MASTER_LEFT, BUTTON_MASTER_RIGHT, BUTTON_MIX, BUTTON_MOD, BUTTON_MUTE, BUTTON_NAV, BUTTON_NAVIGATE, BUTTON_NOTES, BUTTON_NOTE_REPEAT, BUTTON_PAD_MODE, BUTTON_PATTERN, BUTTON_PERFORM, BUTTON_PITCH, BUTTON_PLUGIN, BUTTON_RIGHT, BUTTON_SAMPLE, BUTTON_SCENE, BUTTON_SCREEN_1, BUTTON_SCREEN_2, BUTTON_SCREEN_3, BUTTON_SCREEN_4, BUTTON_SCREEN_5, BUTTON_SCREEN_6, BUTTON_SCREEN_7, BUTTON_SCREEN_8, BUTTON_SELECT, BUTTON_SETTINGS, BUTTON_SHIFT, BUTTON_SNAP, BUTTON_SOLO, BUTTON_STAR, BUTTON_STEP, BUTTON_SWING, BUTTON_TAP, BUTTON_TEMPO, BUTTON_TRANSPORT_ERASE, BUTTON_TRANSPORT_EVENTS, BUTTON_TRANSPORT_GRID, BUTTON_TRANSPORT_LOOP, BUTTON_TRANSPORT_METRO, BUTTON_TRANSPORT_NEXT, BUTTON_TRANSPORT_PLAY, BUTTON_TRANSPORT_PREV, BUTTON_TRANSPORT_RECORD, BUTTON_TRANSPORT_STOP, BUTTON_VARIATION, BUTTON_VOLUME, BUTTON_WHEEL, BUTTON_WHEEL_DOWN, BUTTON_WHEEL_LEFT, BUTTON_WHEEL_RIGHT, BUTTON_WHEEL_TOUCH, BUTTON_WHEEL_UP, CNTRL_DISABLED, CNTRL_FOCUSED, CNTRL_INACTIVE, CNTRL_NO_STATE, CNTRL_OFF, CNTRL_ON, DATA_TRACKING_DIALOG_RESULT_ALLOW, DATA_TRACKING_DIALOG_RESULT_DECLINE, DEVICE_MODE_CONTROLLER, DEVICE_MODE_PLUS, DEVICE_MODE_REBOOTING, DEVICE_MODE_SHUTTING_DOWN, ENCODER_LEVEL, ENCODER_SCREEN_1, ENCODER_SCREEN_2, ENCODER_SCREEN_3, ENCODER_SCREEN_4, ENCODER_SCREEN_5, ENCODER_SCREEN_6, ENCODER_SCREEN_7, ENCODER_SCREEN_8, ENCODER_SWING, ENCODER_TEMPO, ENCODER_VOLUME, ENC_MODE_CONTROL, ENC_MODE_NONE, HUMANIZE, HWDIALOG_RESULT_CANCEL, HWDIALOG_RESULT_OK, HWDIALOG_RESULT_REBOOT, HWDIALOG_RESULT_RECOVERY, HWDIALOG_RESULT_SHUTDOWN, JAM_CONTROLLER_MK1, JOGWHEEL_MODE_CUSTOM, JOGWHEEL_MODE_DEFAULT, JOGWHEEL_MODE_LENGTH, JOGWHEEL_MODE_NOTENUDGE, JOGWHEEL_MODE_OFF, JOGWHEEL_MODE_SWING, JOGWHEEL_MODE_TEMPO, JOGWHEEL_MODE_VOLUME, LAYER_SHIFTED, LAYER_UNSHIFTED, LED_ALL, LED_ARRANGE, LED_AUTO_WRITE, LED_BACK, LED_BROWSE, LED_CHANNEL, LED_CHORDS, LED_CONTROL, LED_DUPLICATE, LED_EDIT_CLEAR, LED_EDIT_COPY, LED_EDIT_NOTE, LED_EDIT_NUDGE, LED_EDIT_PASTE, LED_EDIT_QUANTIZE, LED_EDIT_REDO, LED_EDIT_UNDO, LED_ENTER, LED_F1, LED_F2, LED_F3, LED_FILE, LED_FIX_VELOCITY, LED_FOLLOW, LED_GROUP, LED_GROUP_A, LED_GROUP_B, LED_GROUP_C, LED_GROUP_D, LED_GROUP_E, LED_GROUP_F, LED_GROUP_G, LED_GROUP_H, LED_JOGWHEEL_BROWSE, LED_JOGWHEEL_CHANNEL, LED_JOGWHEEL_EDIT, LED_JOGWHEEL_RING_1, LED_JOGWHEEL_RING_10, LED_JOGWHEEL_RING_11, LED_JOGWHEEL_RING_12, LED_JOGWHEEL_RING_13, LED_JOGWHEEL_RING_14, LED_JOGWHEEL_RING_15, LED_JOGWHEEL_RING_2, LED_JOGWHEEL_RING_3, LED_JOGWHEEL_RING_4, LED_JOGWHEEL_RING_5, LED_JOGWHEEL_RING_6, LED_JOGWHEEL_RING_7, LED_JOGWHEEL_RING_8, LED_JOGWHEEL_RING_9, LED_JOGWHEEL_SWING, LED_JOGWHEEL_TUNE, LED_JOGWHEEL_VOLUME, LED_KEYBOARD, LED_LEFT, LED_LEVEL_COLOR, LED_LEVEL_CUE, LED_LEVEL_GROUP, LED_LEVEL_IN1, LED_LEVEL_IN2, LED_LEVEL_IN3, LED_LEVEL_IN4, LED_LEVEL_LEFT_1, LED_LEVEL_LEFT_10, LED_LEVEL_LEFT_11, LED_LEVEL_LEFT_12, LED_LEVEL_LEFT_13, LED_LEVEL_LEFT_14, LED_LEVEL_LEFT_15, LED_LEVEL_LEFT_16, LED_LEVEL_LEFT_2, LED_LEVEL_LEFT_3, LED_LEVEL_LEFT_4, LED_LEVEL_LEFT_5, LED_LEVEL_LEFT_6, LED_LEVEL_LEFT_7, LED_LEVEL_LEFT_8, LED_LEVEL_LEFT_9, LED_LEVEL_MASTER, LED_LEVEL_MIDI_IN, LED_LEVEL_MIDI_OUT1, LED_LEVEL_MIDI_OUT2, LED_LEVEL_MIDI_OUT3, LED_LEVEL_RIGHT_1, LED_LEVEL_RIGHT_10, LED_LEVEL_RIGHT_11, LED_LEVEL_RIGHT_12, LED_LEVEL_RIGHT_13, LED_LEVEL_RIGHT_14, LED_LEVEL_RIGHT_15, LED_LEVEL_RIGHT_16, LED_LEVEL_RIGHT_2, LED_LEVEL_RIGHT_3, LED_LEVEL_RIGHT_4, LED_LEVEL_RIGHT_5, LED_LEVEL_RIGHT_6, LED_LEVEL_RIGHT_7, LED_LEVEL_RIGHT_8, LED_LEVEL_RIGHT_9, LED_LEVEL_SOUND, LED_LOCK, LED_MACRO, LED_MAIN, LED_MASCHINE, LED_MASTER_LEFT, LED_MASTER_RIGHT, LED_MIX, LED_MOD, LED_MUTE, LED_NAV, LED_NAVIGATE, LED_NOTES, LED_NOTE_REPEAT, LED_PAD_1, LED_PAD_10, LED_PAD_11, LED_PAD_12, LED_PAD_13, LED_PAD_14, LED_PAD_15, LED_PAD_16, LED_PAD_2, LED_PAD_3, LED_PAD_4, LED_PAD_5, LED_PAD_6, LED_PAD_7, LED_PAD_8, LED_PAD_9, LED_PAD_MODE, LED_PATTERN, LED_PERFORM, LED_PITCH, LED_PLUGIN, LED_RESTART, LED_RIGHT, LED_SAMPLE, LED_SCENE, LED_SCREEN_BUTTON_1, LED_SCREEN_BUTTON_2, LED_SCREEN_BUTTON_3, LED_SCREEN_BUTTON_4, LED_SCREEN_BUTTON_5, LED_SCREEN_BUTTON_6, LED_SCREEN_BUTTON_7, LED_SCREEN_BUTTON_8, LED_SELECT, LED_SETTINGS, LED_SHIFT, LED_SNAP, LED_SOLO, LED_STAR, LED_STEP, LED_SWING, LED_TAP, LED_TEMPO, LED_TRANSPORT_ERASE, LED_TRANSPORT_EVENTS, LED_TRANSPORT_GRID, LED_TRANSPORT_LOOP, LED_TRANSPORT_METRO, LED_TRANSPORT_NEXT, LED_TRANSPORT_PLAY, LED_TRANSPORT_PREV, LED_TRANSPORT_RECORD, LED_TRANSPORT_STOP, LED_TS_01, LED_TS_02, LED_TS_03, LED_TS_04, LED_TS_05, LED_TS_06, LED_TS_07, LED_TS_08, LED_TS_09, LED_TS_10, LED_TS_11, LED_TS_12, LED_TS_13, LED_TS_14, LED_TS_15, LED_TS_16, LED_TS_17, LED_TS_18, LED_TS_19, LED_TS_20, LED_TS_21, LED_TS_22, LED_TS_23, LED_TS_24, LED_TS_25, LED_VARIATION, LED_VOLUME, LED_WHEEL_BUTTON_DOWN, LED_WHEEL_BUTTON_LEFT, LED_WHEEL_BUTTON_RIGHT, LED_WHEEL_BUTTON_UP, MASCHINE_CONTROLLER_MH1071, MASCHINE_CONTROLLER_MIKRO_MK1, MASCHINE_CONTROLLER_MIKRO_MK2, MASCHINE_CONTROLLER_MIKRO_MK3, MASCHINE_CONTROLLER_MK1, MASCHINE_CONTROLLER_MK2, MASCHINE_CONTROLLER_MK3, MASCHINE_CONTROLLER_STUDIO_MK1, NEW_DRIVE_DIALOG_RESULT_ADD_NOW, NEW_DRIVE_DIALOG_RESULT_LATER, PAD_1, PAD_10, PAD_11, PAD_12, PAD_13, PAD_14, PAD_15, PAD_16, PAD_2, PAD_3, PAD_4, PAD_5, PAD_6, PAD_7, PAD_8, PAD_9, PAD_MODE_16_VELOCITY, PAD_MODE_KEYBOARD, PAD_MODE_NONE, PAD_MODE_PAGE_DEFAULT, PAD_MODE_PATTERN, PAD_MODE_SCENE, PAD_MODE_SECTION, PAD_MODE_SELECT_NOTE_EVENTS, PAD_MODE_SOUND, PAD_MODE_STEP, PAD_VELOCITY_16_LEVELS, PAD_VELOCITY_FIXED, PAD_VELOCITY_NORMAL, PAGE_ARPEGGIATOR, PAGE_ARRANGER, PAGE_AUDIO_EXPORT, PAGE_BROWSE, PAGE_BUSY, PAGE_CHORD, PAGE_CONTROL, PAGE_DATA_TRACKING_DIALOG, PAGE_DEMO, PAGE_DUPLICATE, PAGE_DUPLICATE_GROUP, PAGE_DUPLICATE_PATTERN, PAGE_DUPLICATE_SCENE, PAGE_DUPLICATE_SECTION, PAGE_EMPTY, PAGE_ENHANCEMENTS, PAGE_ENHANCEMENTS_UNLOCK, PAGE_ENHANCEMENTS_VST_LIST, PAGE_EVENTS, PAGE_EXPAND_YOUR_SOUND, PAGE_FACTORY_RESET, PAGE_FILE, PAGE_FILE_BROWSER_DIALOG, PAGE_FIXED_VELOCITY, PAGE_GRID, PAGE_GROUP, PAGE_KEYBOARD, PAGE_LEARN_MASCHINE, PAGE_LOGIN, PAGE_LOOP, PAGE_MACRO, PAGE_MACRO_ASSIGN, PAGE_MAIN, PAGE_MANAGE_STORAGE, PAGE_MH1071_LOADING, PAGE_MIXER, PAGE_MODAL_DIALOG, PAGE_MODULE, PAGE_MUTE, PAGE_MUTE_GROUP, PAGE_NAVIGATE, PAGE_NEW_DRIVE_DIALOG, PAGE_NOTES, PAGE_PAD, PAGE_PAGE, PAGE_PATTERN, PAGE_PATTERN_LENGTH, PAGE_POWER, PAGE_PROGRESS_DIALOG, PAGE_QUICK_EDIT_GROUP, PAGE_QUICK_EDIT_SWING, PAGE_QUICK_EDIT_TEMPO, PAGE_QUICK_EDIT_VOLUME, PAGE_REC_MODE, PAGE_REPEAT, PAGE_ROOT, PAGE_SAMPLING, PAGE_SAVE_AS, PAGE_SAVE_DIALOG, PAGE_SCENE, PAGE_SECTION, PAGE_SELECT, PAGE_SETTINGS, PAGE_SIXTEEN_VEL, PAGE_SNAPSHOTS, PAGE_SOLO, PAGE_SOLO_GROUP, PAGE_STEP, PAGE_STEP_MOD, PAGE_STEP_STUDIO, PAGE_TAP_TEMPO, PAGE_TEXT_INPUT_DIALOG, PAGE_USB_STORAGE_MODE, PAGE_VARIATION, PAGE_VIEW, PAGE_WARNING_PLUGIN_UPDATE, PAGE_WARNING_SYSTEM_UPDATE, PAGE_WARNING_SYSTEM_UPDATE_READY, PAGE_WELCOME_ACTIVATING, PAGE_WELCOME_ACTIVATION_SUCCESSFUL, PAGE_WELCOME_CONFIRM_ACTIVATION, PAGE_WELCOME_CONNECT_TO_WIFI, PAGE_WELCOME_ERROR_TRY_AGAIN, PAGE_WELCOME_LOGIN_SUCCESSFUL, PAGE_WELCOME_SPLASH, PAGE__FIRST_MODIFIER, PAGE__LAST_MODIFIER, RANDOMIZE, SCREENBUTTON_MODE_ARP_PRESETS, SCREENBUTTON_MODE_NONE, SCREENBUTTON_MODE_SCENES, SETTINGS_ABOUT, SETTINGS_AUDIO, SETTINGS_CATEGORIES_PER_ROW, SETTINGS_GENERAL, SETTINGS_HARDWARE, SETTINGS_LIBRARY, SETTINGS_MIDI, SETTINGS_NETWORK, SETTINGS_SYSTEM, STRUM_MODE_CHORD, STRUM_MODE_GUITAR, STRUM_MODE_USER, STRUM_MODE_VELOCITY, TEXT_INPUT_KEYBOARD_FILENAME, TEXT_INPUT_KEYBOARD_REGULAR, TEXT_INPUT_MODE_PASSWORD, TEXT_INPUT_MODE_PLAINTEXT, TS_MODE_MOD, TS_MODE_NOTES, TS_MODE_OFF, TS_MODE_PERFORM, TS_MODE_PITCH, ZONE_CONTROLBUTTONS, ZONE_ERPS, ZONE_GROUPBUTTONS, ZONE_JOGWHEEL, ZONE_PADS, ZONE_SCREENINFO, ZONE_SOFTBUTTONS.

### `NI.HW.ControllerBase` (a type)

Members: getEncoderMode, getShiftButtonPressed, hasColorLUT, isDCInConnected, resetAllLEDs, setDeviceMode, setEncoderMode, updateLEDs, writeUserData.

### `NI.HW.FEATURE`

Constants: CHANNEL, JOGWHEEL, JOYCODER, MK3, PADS, PAGE_STACK, SCREEN_TYPE_STUDIO.

### `NI.HW.HWParameter` (a type)

Members: maschineParameter, name, new, valueStringShort.

### `NI.HW.HardwareAlgorithms`

Functions: getFirmwareSupportsHeadphoneMixing.

### `NI.HW.HardwareDisplay` (a type)

Members: getOverlayRoot, getPageStack, getSharedRoot, stopTransferThread.

### `NI.HW.HardwareInterface` (a type)

Members: getFocusJamControllerModel, subscribeToDevices.

### `NI.HW.MH1071` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.MaschineControllerBase` (a type)

Members: addAccessibilityControlData, calcDefaultVelocity, clearAccessibilityControlData, getCapacitiveFeaturesEnabled, getContext, getControllerAcronym, getControllerModel, getControllerName, getDefaultWheelDelta, getHardwareDisplay, getJogWheelMode, getNumConnectedPedals, getPadMode, getPageStack, getScreenButtonMode, getWheelPressed, hasRGBLEDs, isExternalAccessibilityRunning, isInModalState, isMikro, onTapTempo, resetJogWheelMode, resetTapTempo, setAccessibilityControlState, setJogWheelMode, setLEDColor, setLEDColorLUT, setLEDLevel, setPadMode, setScreenButtonMode, setTempJogWheelMode, triggerAccessibilitySpeech, updateLEDs.

### `NI.HW.MaschineMK2` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.MaschineMK3` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.MaschineMikroMK1` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.MaschineMikroMK2` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.MaschineMikroMK3` (a type)

Members: focusedParameter, isStepEditorFollowEnabled.

### `NI.HW.MaschineStudioMK1` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

### `NI.HW.OSO` (a type)

Members: new, setPicture, show.

### `NI.HW.PageStack` (a type)

Members: getNumPages, getPageAt, getPagePinState, getTopPage, isPageInStack, isPagePinnable, isPageStackChanged, isRootPage, setPagePinState, setPageStackChanged.

### `NI.HW.PageStackBase` (a type)

Members: isTopPage, popPage, popToBottomPage, pushPage, removePage, replaceBottomPage, replacePage.

### `NI.HW.ProjectFileCommands`

Functions: loadRecentProject, newProject, saveProject, saveProjectCopy.

## NI.NSA

### `NI.NSA`

Constants: MIDI_SYNC_DISABLED, MIDI_SYNC_RECEIVE, MIDI_SYNC_SEND.

### `NI.NSA.InterfaceNSA` (a type)

Members: getCurrentBufferSizeIndex, getCurrentBufferSizeValue, getCurrentClockOffset, getCurrentDevice, getCurrentDriver, getCurrentSamplerate, getDeviceCount, getDeviceName, getDeviceOutputLatency, getDriverCount, getDriverName, getInternalChannelString, getInternalChannelsCount, getLatency, getMappedChannel, getMidiDeviceState, getMidiDeviceString, getMidiDevicesCount, getMidiSyncStatus, getPhysicalChannelString, getPhysicalChannelsCount, getSamplerateCount, getSamplerateValue, isDeviceRunning, isDeviceUnplugged, refreshSamplerate, setBufferSize, setBufferSizeIndex, setClockOffset, setDevice, setDeviceByID, setDriver, setMappedChannel, setMidiSyncStatus, setSamplerate, storeSetup, toggleMidiDevice.

## NI.PreferencesKompleteKontrolS

### `NI.PreferencesKompleteKontrolS` (a type)

Members: getDisplayBrightness, getVelocityCurve, new, read, setDisplayBrightness, setVelocityCurve, write.

## NI.UTILS

### `NI.UTILS`

Functions: getManagedResource, getScriptFromResource, getUserHomeDir, isDebugVersion, isFeatureOn, isStandalone, removeStringParensAndWhitespace.

Constants: CONST_MIN_SNAP, CONST_SCENES_PER_BANK, TICKS_PER_QUARTER.

### `NI.UTILS.FutureTimepoint` (a type)

Members: isPassed, remainingSeconds, setInSeconds.

### `NI.UTILS.LevelScale`

Functions: amplitudeScaling2LevelApprox, convertLevelTodB, convertLevelTodBNormalized, dBValueToString, level2ValueString.

### `NI.UTILS.NativeOSBrowserHelpers`

Functions: contentPathAliasForUuid.

### `NI.UTILS.NativeOSHelpers`

Functions: enableUSBStorageMode, isEnhancementEnabled, isFirstBoot, isReloadingResources, isStagingAPIUsed, listCustomVstScanResults, listCustomVsts, mdnsHostName, poweroff, previousResourcesVersion, queryEnhancementsUnlocked, reboot, rebootToRecovery, resourceExportStatus, resourcesSource, resourcesVersion, runEnhancementAction, scanAndUpdate, setEnhancementEnabled, takeResourcesNotice, unlockEnhancements, welcomeProjectPath.

### `NI.UTILS.NativeOSHelpers.RecoveryAppMode`

Constants: Auto, FactoryReset, Manual.

### `NI.UTILS.Path` (a type)

Members: parent_path.

### `NI.UTILS.Picture` (a type)

Members: getHeight, getWidth, new.

### `NI.UTILS.PictureManager`

Functions: clearCache, getPictureOrLoadFromDisk.

### `NI.UTILS.ScaleHelper`

Functions: getBankScaleOffsetForNote, getNoteNameChromatic.

### `NI.UTILS.StringUnits`

Functions: noteToString.

### `NI.UTILS.Symbol` (a type)

Defines no members itself; a type it is based on may (the dump does not say which).

## Types that no NI table names

Objects of these types come back from calls. Their members:

- `ControllerPageStackBase<tPage>`: isTopPage, popPage, popToBottomPage, pushPage, removePage, replaceBottomPage, replacePage.
- `LuaResourceLoader`: hasModule, loadModuleFromResource, new.
- `MaschineController<Controller>`: focusedParameter, isStepEditorFollowEnabled.
- `MaschineNumericParameter<bool>`: getValue, isBipolar.
- `MaschineNumericParameter<double>`: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar, setCapacitiveMode.
- `MaschineNumericParameter<float>`: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar, setCapacitiveMode.
- `MaschineNumericParameter<int>`: getMax, getMin, getValue, isBipolar, setCapacitiveMode.
- `MaschineNumericParameter<long int>`: getMax, getMin, getNormalizedValue, getNumSteps, getValue, isBipolar.
- `MaschineNumericParameter<long unsigned int>`: getAsString, getMax, getMin, getNormalizedValue, getNumSteps, getValue, getValueConverted, isBipolar.
- `ObjectMap<long unsigned int, EventPattern>`: empty, find, getFocusObject, getNext, getPrev, new, size.
- `ObjectMap<long unsigned int, Section>`: empty, find, getFocusObject, getNext, getPrev, new, size.
- `ObjectVector<Group>`: at, calcIndex, getFocusObject, isFocusObjectChanged, isInSelection, isSelectionChanged, isSizeChanged, new, size.
- `ObjectVector<Scene>`: at, calcIndex, getFocusObject, isSortOrderChanged, new, size.
- `ObjectVector<Sequence>`: isSizeChanged, new.
- `ObjectVector<Slot>`: at, calcIndex, empty, getFocusObject, isFocusObjectChanged, new, size.
- `ObjectVector<Song>`: getFocusObject, getSongByIndex, new, size.
- `ObjectVector<Sound>`: at, calcIndex, getFocusObject, isInSelection, isSelectionChanged, new, size.
- `ObjectVector<Take>`: at, calcIndex, getFocusObject, new, size.
- `ObjectVector<Zone>`: calcIndex, getFocusObject, new, size.
- `PictureWidget<Bar>`: new, resetBGColor, resetPicture, setBGColor, setPicture, showPicture.
- `PreferencesColors`: getGroupColorSetting, getSceneColorSetting, getSoundColorSetting, isLoadWithColors, new, setGroupColorSetting, setLoadWithColors, setSceneColorSetting, setSoundColorSetting, write.
- `PreferencesGeneral`: getDefaultMidiInput, getLoadLastProjectAtStartup, getPatternAutoGrow, getPatternLengthBars, getPatternLengthBeats, getPatternLengthSixteenths, new, setDefaultMidiInput, setLoadLastProjectAtStartup, setPatternAutoGrow, setPatternLengthBars, setPatternLengthBeats, setPatternLengthSixteenths.
- `Range<int>`: new.
- `Range<long unsigned int>`: getMax, getMin, new, setMax, setMin.
- `TextPanel<Button>`: getText, setAutoResize, setPaletteColorIndex, setText.
- `TextPanel<Label>`: doesTextFit, getText, setAutoResize, setPaletteColorIndex, setText.
- `VectorExt<EventPatternEditorGrid>`: new, setFocusItem.
- `VectorExt<HWMixerBar>`: getItemOffset, getScrollbar, getWidgetAt, isMoving, new, setFocusItem, setItemOffset, shiftFocusItem, style.
- `VectorExt<HWPluginItem>`: getItemOffset, getScrollbar, getWidgetAt, new, setFocusItem, setItemOffset, shiftFocusItem, style.
- `VectorExt<HWProductIconRow>`: getItemOffset, getScrollbar, getWidgetAt, isMoving, new, setFocusItem, setItemOffset, shiftFocusItem, style.
- `VectorExt<Label>`: getBar, getFocusItem, getItemOffset, getNumFullyVisibleItems, getScrollbar, getWidgetAt, new, setFocusItem, setItemOffset, shiftFocusItem, style.
- `VectorExt<ResultListItemWidget>`: getNumFullyVisibleItems, getScrollbar, new, setItemOffset, style.
- `array<float, 2>`: new.
- `flat_map<long int, float>`: clear.
- `set<Event*>`: clear, empty, insert, size.
- `vector<basic_string<char>>`: at, new, size.
- `vector<const ModuleInfo*>`: new, size.
- `vector<int>`: clear, new, push_back, size.

@echo off
setlocal
call "%~dp0EnginePath.cmd" || exit /b 1
cd /d "%~dp0"
if not exist Temp mkdir Temp
set TMP=%~dp0Temp
set TEMP=%TMP%
call "%JNU_UE_ROOT%\Engine\Build\BatchFiles\Build.bat" JNUverseEditor Win64 Development -Project="%~dp0JNUverse.uproject" -WaitMutex -NoHotReloadFromIDE -NoUBA -MaxParallelActions=4

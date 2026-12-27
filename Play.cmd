@echo off
setlocal
call "%~dp0EnginePath.cmd" || exit /b 1
cd /d "%~dp0"
if not exist Binaries\Win64\UnrealEditor-JNUverse.dll call Build.cmd
if not exist Binaries\Win64\UnrealEditor-JNUverse.dll (pause & exit /b 1)
start "" "%JNU_UE_ROOT%\Engine\Binaries\Win64\UnrealEditor.exe" "%~dp0JNUverse.uproject" -game -windowed -ResX=1440 -ResY=810 -NoSplash

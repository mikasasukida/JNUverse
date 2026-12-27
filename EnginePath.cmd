@echo off
if not defined JNU_UE_ROOT if exist "%~dp0..\UE_5.7\Engine\Build\BatchFiles\Build.bat" set "JNU_UE_ROOT=%~dp0..\UE_5.7"
if not defined JNU_UE_ROOT set "JNU_UE_ROOT=%~d0\UE_5.7"
if exist "%JNU_UE_ROOT%\Engine\Build\BatchFiles\Build.bat" exit /b 0
echo Set JNU_UE_ROOT to the Unreal Engine 5.7 installation directory.
exit /b 1

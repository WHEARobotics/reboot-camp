:: Batch file to change to the proper folder and set up the environment.
:: This file assumes that the package manager "uv" is on your computer and you have already
:: created a virtual environment in the [YourFolderName] folder called ".venv".
@echo off
echo ===================================================================================
echo ==== Setup batch file for reboot-camp====
echo =
echo    Usage:
echo    To deploy, "robotpy deploy" when you are in that same folder.
echo    To deploy, "robotpy --main src\<foldername>\robotname.py deploy" when you are in the [YourFolderName] folder.
echo = 
echo    For more details about updating and deploying, see the docs folder.
echo =
echo ===================================================================================

:: Change to the proper directory, the git repository for the [YourFolderName] code.
cd %USERPROFILE%\Desktop\reboot-camp

:: Activate the virtual environment set up for robotpy.
call .\.venv\Scripts\activate.bat

:: Stop in a command prompt.
cmd /k
@echo on

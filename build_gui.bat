@echo off
echo Building Hill Cipher GUI...
pyinstaller --onefile --windowed --name "HillCipher" --icon=NONE hill_cipher_gui.py
echo.
echo Build complete! Check the 'dist' folder for HillCipher.exe
pause

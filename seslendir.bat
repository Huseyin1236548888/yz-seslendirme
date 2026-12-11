@echo off
chcp 65001 >nul
rem Bir .txt dosyasini bu dosyanin uzerine surukleyip birak.
if "%~1"=="" (
  echo Seslendirilecek .txt dosyasini bu dosyanin uzerine surukleyip birak.
  pause
  exit /b
)
where py >nul 2>nul && (set PY=py) || (set PY=python)
%PY% --version >nul 2>nul || (
  echo Python bulunamadi. https://www.python.org/downloads/ adresinden kur, "Add to PATH" kutusunu isaretle.
  pause
  exit /b
)
%PY% -c "import piper_tts" >nul 2>nul || %PY% -m pip install --user piper-tts
%PY% "%~dp0seslendir.py" "%~1"
pause

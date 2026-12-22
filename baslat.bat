@echo off
chcp 65001 >nul
title Anahtar Kelime Bulucu
cd /d "%~dp0src"
set "PYTHONUTF8=1"
set "HF_HUB_DISABLE_SYMLINKS_WARNING=1"
set "HF_HUB_VERBOSITY=error"
set "PORT=8000"

rem Uygulama zaten aciksa ikinci kez baslatma, sadece sayfayi ac
curl -s -m 3 http://localhost:%PORT%/api/models 2>nul | findstr /c:"embeddings" >nul
if not errorlevel 1 (
    echo Uygulama zaten açık, tarayıcıda gösteriliyor...
    start "" http://localhost:%PORT%
    exit /b 0
)

rem 8000 portunu baska bir program kullaniyorsa 8080'e gec
netstat -ano | findstr /c:":%PORT% " | findstr LISTENING >nul
if not errorlevel 1 set "PORT=8080"

rem Python'u bul
set "PY="
python -c "import sys" >nul 2>nul
if not errorlevel 1 set "PY=python"
if not defined PY (
    py -3 -c "import sys" >nul 2>nul
    if not errorlevel 1 set "PY=py -3"
)
if not defined PY (
    echo Python bulunamadı. https://www.python.org adresinden kurun,
    echo kurulumda "Add Python to PATH" kutusunu işaretleyin.
    pause
    exit /b 1
)

rem Gerekli kutuphaneler kurulu mu?
%PY% -c "import importlib.util as u,sys; sys.exit(any(u.find_spec(m) is None for m in ('numpy','sklearn','sklearn_crfsuite','pandas','pyarrow','torch','sentence_transformers','pypdf')))" >nul 2>nul
if errorlevel 1 (
    echo Bazı Python kütüphaneleri eksik. Kurulum internetten indirme yapar ve uzun sürebilir.
    choice /c EH /m "Şimdi kurulsun mu? E=Evet, H=Hayır"
    if errorlevel 2 exit /b 1
    %PY% -m pip install -r "%~dp0requirements.txt"
    if errorlevel 1 (
        echo Kurulum tamamlanamadı. Yukarıdaki hata mesajına bakın.
        pause
        exit /b 1
    )
)

echo Uygulama başlatılıyor, hazır olunca tarayıcıda kendiliğinden açılacak...
echo Kullanırken bu pencereyi kapatmayın. Uygulamayı kapatmak için pencereyi kapatmanız yeterli.
echo.
%PY% app.py --port %PORT% %*
echo.
echo Uygulama durdu. Beklenmedik bir durumsa yukarıdaki hata mesajına bakın.
pause
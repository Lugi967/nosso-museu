@echo off
setlocal
cd /d "%~dp0"
call "%~dp0ATUALIZAR.bat"
set "MUSEU_GODOT=%~dp0ferramentas\godot\Godot_v4.5.1-stable_win64.exe"
if not exist "%MUSEU_GODOT%" (
  where godot >nul 2>nul
  if errorlevel 1 (
    echo Godot nao encontrado. Importe jogo-museu\project.godot no Godot 4.5.1.
    pause
    exit /b 1
  )
  set "MUSEU_GODOT=godot"
)
echo Preparando as imagens do jogo...
start "" /wait "%MUSEU_GODOT%" --headless --path "%~dp0jogo-museu" --import
rem O Godot regrava os .import com outro fim de linha; sem diferenca real, so atualiza o indice.
git diff --quiet >nul 2>nul && git add -u >nul 2>nul
start "Nosso Museu" "%MUSEU_GODOT%" --path "%~dp0jogo-museu" --log-file "res://jogo.log"

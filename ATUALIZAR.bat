@echo off
setlocal
cd /d "%~dp0"
where git >nul 2>nul
if errorlevel 1 (
  echo [AVISO] Git nao encontrado. Abrindo a copia local sem atualizar.
  exit /b 1
)
git rev-parse --show-toplevel >nul 2>nul
if errorlevel 1 (
  echo [AVISO] Esta copia nao e um clone Git. Baixe ou clone a versao atual no GitHub.
  exit /b 1
)
git diff --quiet
if errorlevel 1 (
  echo [AVISO] Ha alteracoes locais. Atualizacao cancelada para preservar seu trabalho.
  exit /b 1
)
git diff --cached --quiet
if errorlevel 1 (
  echo [AVISO] Ha alteracoes preparadas para commit. Atualizacao cancelada.
  exit /b 1
)
git -c credential.interactive=never pull --ff-only origin main
if errorlevel 1 (
  echo [AVISO] Nao foi possivel atualizar. Sua copia local foi preservada.
  exit /b 1
)
echo [OK] Versao atualizada com origin/main.
exit /b 0

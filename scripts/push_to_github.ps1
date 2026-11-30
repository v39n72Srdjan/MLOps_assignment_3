# First push of the project to an EMPTY GitHub repository (branch main).
# Usage:  .\scripts\push_to_github.ps1 -RepoUrl https://github.com/<user>/<repo>.git
# Authentication uses your normal Git credentials; no token is stored in the repo.
param([Parameter(Mandatory = $true)][string]$RepoUrl)
$ErrorActionPreference = "Stop"
Set-Location (Split-Path -Parent $PSScriptRoot)

if (-not (Test-Path .git)) { git init -b main }
git branch -M main
git add .
git commit -m "Assignment 3: three GitHub Actions pipelines (train, monitor, retrain)"   # "nothing to commit" is fine

if (git remote | Select-String -Quiet "^origin$") { git remote set-url origin $RepoUrl }
else { git remote add origin $RepoUrl }

git push -u origin main
if ($LASTEXITCODE -ne 0) { throw "git push failed - see the error above (check the URL and your login/token)" }
Write-Host "`nPushed. Open the Actions tab of the repository to watch Pipeline 1 run."

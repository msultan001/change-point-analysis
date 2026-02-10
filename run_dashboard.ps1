# Start Backend
Start-Process -FilePath "python" -ArgumentList "backend/app.py" -WorkingDirectory "$PSScriptRoot" -WindowStyle Normal

# Start Frontend
Start-Process -FilePath "npm" -ArgumentList "run dev" -WorkingDirectory "$PSScriptRoot/frontend" -WindowStyle Normal

Write-Host "Dashboard started. Backend on port 5000, Frontend on port 5173."

$frontend = "c:\Users\suchi\OneDrive\Documents\AI - AGENT SECURITY MONITORING SYSTEM\sentinelai\frontend"
Set-Location $frontend
try {
    & "$frontend\node_modules\.bin\vite.cmd" preview --port 5173 --host 2>&1 | Out-File -FilePath "$frontend\server.log" -Append
} catch {
    $_ | Out-File -FilePath "$frontend\server.log" -Append
}

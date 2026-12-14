Set-Location "c:\Users\suchi\OneDrive\Documents\AI - AGENT SECURITY MONITORING SYSTEM\sentinelai\frontend"
$job = Start-Job -ScriptBlock {
    Set-Location "c:\Users\suchi\OneDrive\Documents\AI - AGENT SECURITY MONITORING SYSTEM\sentinelai\frontend"
    & "node_modules\.bin\vite.cmd" preview --port 5173 --host 2>&1
}
Start-Sleep -Seconds 8
$conn = Get-NetTCPConnection -LocalPort 5173 -ErrorAction SilentlyContinue | Where-Object { $_.State -eq 'Listen' }
if ($conn) { "SERVER WORKS - listening on 5173" } else { "NOT LISTENING" ; "--- output ---" ; Receive-Job $job -Keep | Select-Object -First 15 }
Stop-Job $job -ErrorAction SilentlyContinue
Remove-Job $job -Force -ErrorAction SilentlyContinue

Write-Host "Pinging http://127.0.0.1:5000/health ..."
try {
    $r = Invoke-RestMethod http://127.0.0.1:5000/health
    if ($r.ok) {
        Write-Host "Health OK ✅"
        $r
    } else {
        Write-Host "Health failed ❌"
        $r
    }
} catch {
    Write-Host "Health check failed ❌  $_"
}

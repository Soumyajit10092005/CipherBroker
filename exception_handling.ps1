$num = Read-Host -Prompt "Please Enter the numerator "
$denom = Read-Host -Prompt "Please Enter the denominator "

try {
    $res = ($num / $denom)
    Write-Host "Run Normally"
    Write-Host "Result is : $res"
}
catch {
    Write-Host "Error : $($_.Exception.Message)"
}

function test-google {
 [cmdletBinding()]
    param(
    [Parameter(Mandatory)]
        [int32]$PingCount
    )
    Test-Connection 8.8.8.8 -Count $PingCount
    Write-Error -Message "wait this is errr " -ErrorAction Stop
}

test-google
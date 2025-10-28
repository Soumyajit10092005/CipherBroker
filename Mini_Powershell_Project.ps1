# Collect Computer Information
$comp_info = @("WindowsCurrentVersion", "WindowsInstallationType","WindowsProductName","WindowsRegisteredOwner",
"WindowsVersion","BiosBIOSVersion","BiosManufacturer","BiosName","BiosVersion",
"CsDNSHostName","CsModel","CsNetworkAdapters","CsProcessors","CsSystemType",
"CsTotalPhysicalMemory","TimeZone","LogonServer",
"OsTotalVisibleMemorySize","OsFreePhysicalMemory","OsInUseVirtualMemory"
)

# Define Output File
$output_file = "C:\Users\soumy\OneDrive\Desktop\resultShell.txt"
$folder = Split-Path $output_file
If (-not(Test-Path $folder)){
    New-Item -Path $folder -ItemType Directory | Out-Null

}
# Clear file if it's does not exists
Clear-Content -Path $output_file -ErrorAction SilentlyContinue

# Write Header
"-----System Information-----" | Out-File -FilePath $output_file

Foreach($info in $comp_info){
    $details = Get-ComputerInfo -Property $info
    "$info : $details" | Out-File -FilePath $output_file -Append

}

# Get Running Processes on target Computer
"-----Running Processes-----" | Out-File -FilePath $output_file -Append
Get-Process | Out-File -FilePath $output_file -Append

# Get drive information on target Computer
"-----Drive Information-----" | Out-File -FilePath $output_file -Append
Get-Volume | Out-File -FilePath $output_file -Append



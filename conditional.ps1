$name = Read-Host -Prompt "What is your name "
If ($name -eq "Jetray") {
        Write-Host "You are really Ben 10 Fan, buddy"
    } Else {
        Write-host "You are a simple child"
    }
# Another part
$age = Read-Host -prompt "what is your age ? "
$salary = Read-Host -prompt "what is your salary ? "
If ($age -ge 18 -and $salary -le 10000){
        Write-Host "You can now make Girl-Friend"
    } Elseif ($age -ge 18 -and ($salary -ge 10000 -and $salary -le 60000)) {
            Write-Host "You can marry now"
        } Elseif ($age -ge 52 -and ($salary -ge 700000)) {
                Write-Host "This is your retired time" 
            } Else {
                    Write-Host "Get a cool and high payable job"

                }
# My First code in powershell
write-Host "Hacker Arrived" -NoNewline
Write-Host "No system is safe"
$fruit = "mango"
Write-Host $fruit
$fruit | Select-Object -Property *


$array = @('banana','cucumber','guava','apple')
$array[1]
$array += 'hacker'
$array

$dict = @{"fruit" = "mango"; "place" = "tajmahal"; "area" = "mumbai"} 
$name = Read-Host -Prompt "What is your name "
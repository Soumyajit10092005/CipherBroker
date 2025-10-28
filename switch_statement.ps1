$name = Read-Host -Prompt "What is your name ? "
switch($name) {
    "bigchill" { Write-Host "You are really cool"; break }
    "strongfire" { Write-Host "You are really Firehouse"; break }
    "waterhazard" { Write-Host "You are so liquid"; break }
    "wraith" {Write-Host "Why so angry ?";break}


}
$exclude = @("venv", "bot-desktop.zip")
$files = Get-ChildItem -Path . -Exclude $exclude
Compress-Archive -Path $files -DestinationPath "bot-desktop.zip" -Force
function ConvertTo-Label {
    param([string[]]$Names)

    $Names | ForEach-Object { $_.Trim().ToLowerInvariant() } |
        Where-Object { $_.Length -gt 0 }
}

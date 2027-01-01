function Get-Largest {
    param([object[]]$Items)

    $Items | Sort-Object @{ Expression = 'Size'; Descending = $true }, Name |
        Select-Object -ExpandProperty Name
}

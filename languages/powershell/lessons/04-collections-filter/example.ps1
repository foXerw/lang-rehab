function Select-Above {
    param([int[]]$Values, [int]$Limit)

    $Values | Where-Object { $_ -gt $Limit }
}

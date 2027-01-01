function ConvertTo-Count {
    param([string]$Text)

    $number = 0
    if ([int]::TryParse($Text, [ref]$number)) { return $number }
    return -1
}

function Get-StatusGroup {
    param([int]$Code)

    switch ($Code) {
        { $_ -ge 200 -and $_ -lt 300 } { 'ok'; break }
        { $_ -ge 400 -and $_ -lt 500 } { 'client'; break }
        default { 'other' }
    }
}

$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal (Format-Ticket 7) 'JOB-0007'
Assert-Equal (Format-Ticket 12345 'PR') 'PR-12345'
Assert-Equal (Format-Ticket 0 'a') 'a-0000'
'PASS'

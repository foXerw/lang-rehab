$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

$items = @([pscustomobject]@{Name='b'; Size=2},
           [pscustomobject]@{Name='a'; Size=2},
           [pscustomobject]@{Name='x'; Size=3})
Assert-Equal @(Get-Largest $items) @('x', 'a', 'b')
Assert-Equal @(Get-Largest @()) @()
'PASS'

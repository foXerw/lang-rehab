$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal (1, -3, 7 | Measure-Total) 5
Assert-Equal (@() | Measure-Total) 0
Assert-Equal (-2 | Measure-Total) (-2)
Assert-Equal (2147483647, 1 | Measure-Total) 2147483648
'PASS'

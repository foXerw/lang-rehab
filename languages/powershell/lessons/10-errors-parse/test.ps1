$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal (ConvertTo-Count '0') 0
Assert-Equal (ConvertTo-Count ' 42 ') 42
Assert-Equal (ConvertTo-Count 'x') (-1)
Assert-Equal (ConvertTo-Count '2147483648') (-1)
'PASS'

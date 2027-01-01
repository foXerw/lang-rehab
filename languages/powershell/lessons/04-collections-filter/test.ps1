$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal @(Select-Above @(5, 3, 5, 2) 3) @(5, 5)
Assert-Equal @(Select-Above @() 0) @()
Assert-Equal @(Select-Above @(0, -1) -1) @(0)
'PASS'

$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal @('a', 'b' | Add-Label -Prefix '#') @('#a', '#b')
Assert-Equal @('' | Add-Label -Prefix 'x') @('x')
Assert-Equal @(@() | Add-Label -Prefix '_') @()
'PASS'

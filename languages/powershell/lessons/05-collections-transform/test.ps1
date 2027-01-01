$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal @(ConvertTo-Label @(' A B ', '', 'C')) @('a b', 'c')
Assert-Equal @(ConvertTo-Label @(' ')) @()
'PASS'

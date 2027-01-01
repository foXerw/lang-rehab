$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal (Test-Ready 'Ready') $true
Assert-Equal (Test-Ready 'ready') $false
Assert-Equal (Test-Ready '') $false
Assert-Equal (Test-Ready ' Ready') $false
'PASS'

$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

Assert-Equal (Get-StatusGroup 200) 'ok'
Assert-Equal (Get-StatusGroup 299) 'ok'
Assert-Equal (Get-StatusGroup 300) 'other'
Assert-Equal (Get-StatusGroup 404) 'client'
Assert-Equal (Get-StatusGroup 500) 'other'
'PASS'

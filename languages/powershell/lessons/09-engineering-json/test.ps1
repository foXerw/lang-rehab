$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

$json = '{"services":[{"name":"db","enabled":false},{"name":"api","enabled":true}]}'
Assert-Equal @(Get-EnabledService $json) @('api')
Assert-Equal @(Get-EnabledService '{"services":[]}') @()
'PASS'

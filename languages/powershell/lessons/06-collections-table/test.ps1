$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

$config = @{ n = 0; debug = $false; text = '' }
Assert-Equal (Get-Setting $config n 1) 0
Assert-Equal (Get-Setting $config debug 1) $false
Assert-Equal (Get-Setting $config text 1) ''
Assert-Equal (Get-Setting $config missing 1) 1
'PASS'

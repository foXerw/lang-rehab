$ErrorActionPreference = 'Stop'
. "$PSScriptRoot/exercise.ps1"

function Assert-Equal($Actual, $Expected) {
    $left = ConvertTo-Json -InputObject $Actual -Compress
    $right = ConvertTo-Json -InputObject $Expected -Compress
    if ($left -cne $right) {
        throw "Expected $right, got $left"
    }
}

$item = New-Usage disk 12 4
Assert-Equal ($item -is [pscustomobject]) $true
Assert-Equal $item.Name 'disk'
Assert-Equal $item.Used 4
Assert-Equal $item.Free 8
Assert-Equal (New-Usage x 0 0).Free 0
'PASS'

function Get-EnabledService {
    param([string]$Json)

    $config = ConvertFrom-Json -InputObject $Json
    $config.services | Where-Object { $_.enabled } | ForEach-Object { $_.name }
}

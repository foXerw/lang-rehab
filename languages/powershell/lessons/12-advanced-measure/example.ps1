function Measure-Total {
    param([Parameter(ValueFromPipeline)][int]$Value)

    begin { $total = 0L }
    process { $total += $Value }
    end { $total }
}

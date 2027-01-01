function Test-Ready {
    param([string]$State)

    $State -ceq 'Ready'
}

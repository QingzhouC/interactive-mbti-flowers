def onValueChange(channel, sampleIndex, val, prev):
    az = op('select1')[0]
    spin = op('math1')[0]
    state = op('state')

    # anxiety（heighest priority）
    if spin > 200:
        state.par.value0 = 2

    # calm
    elif 0.85 < az < 1.05:
        state.par.value0 = 3

    # joy
    elif az < 0:
        state.par.value0 = 0

    # sadness
    elif az > 0:
        state.par.value0 = 1

    return
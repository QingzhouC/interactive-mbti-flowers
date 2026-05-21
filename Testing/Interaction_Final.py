def onValueChange(channel, sampleIndex, val, prev):
    az_op = op('select1')
    speed_op = op('math4')
    state = op('state')

    if az_op is None or speed_op is None:
        return
    az = az_op[0] if az_op.numChans > 0 else 0
    speed = speed_op[0] if speed_op.numChans > 0 else 0

    # anxiety（highest priority）
    if speed > 120:
        state.par.value0 = 2

    # sadness
    elif az > 0.3:
        state.par.value0 = 1

    # joy
    elif az < -0.3:
        state.par.value0 = 0

    # calm
    elif abs(az + 0.04) < 0.03:
        state.par.value0 = 3

    return
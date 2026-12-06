# Backtest model

Events are ordered by timestamp; bid and ask updates establish a synthetic top of book; trade events exercise a toy signal and risk book. Orders exceeding maximum order quantity or absolute position are rejected. The example is synthetic and omits fees, slippage, queue position, market impact, exchange latency, corporate actions and realistic order execution. Do not interpret outputs as a trading strategy result.

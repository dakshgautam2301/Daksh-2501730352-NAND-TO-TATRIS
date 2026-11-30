
    // Capstone Part C - Roll 52
    // 16 pixels wide and 20 rows high
    // Starts at screen row 52

    @state
    M=0

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JGT

    @state
    D=M
    @CLEAR
    D;JGT

    @LOOP
    0;JMP

(DRAW)
    @state
    D=M
    @LOOP
    D;JGT

    @18048
    D=A
    @pointer
    M=D

    @20
    D=A
    @rows
    M=D

(DRAWROW)
    @pointer
    A=M
    M=-1

    @pointer
    D=M
    @32
    D=D+A
    @pointer
    M=D

    @rows
    M=M-1
    D=M
    @DRAWROW
    D;JGT

    @state
    M=1

    @LOOP
    0;JMP

(CLEAR)
    @18048
    D=A
    @pointer
    M=D

    @20
    D=A
    @rows
    M=D

(CLEARROW)
    @pointer
    A=M
    M=0

    @pointer
    D=M
    @32
    D=D+A
    @pointer
    M=D

    @rows
    M=M-1
    D=M
    @CLEARROW
    D;JGT

    @state
    M=0

    @LOOP
    0;JMP

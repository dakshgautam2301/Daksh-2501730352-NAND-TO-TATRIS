
    // Draw a rectangle
    // Height is stored in RAM[0]

    @0
    D=M
    @height
    M=D

    @SCREEN
    D=A
    @pointer
    M=D

(LOOP)
    @height
    D=M
    @END
    D;JEQ

    @pointer
    A=M
    M=-1

    @pointer
    D=M
    @32
    D=D+A
    @pointer
    M=D

    @height
    M=M-1
    D=M
    @LOOP
    D;JGT

(END)
    @END
    0;JMP

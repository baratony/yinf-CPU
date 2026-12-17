`timescale 1ns / 1ps

module top_v3_tb;

    // 1. Declare signals (reg for DUT inputs, wire for DUT outputs)
    reg  clk;
    reg  [7:0] out;

    // 2. Instantiate the Design Under Test (DUT)
    top_v3 uut (
        .clk(clk),
        .Out(out)
    );

    // 3. Generate a 100 MHz clock (10 ns period -> toggle every 5 ns)
    initial clk = 0;
    always #5 clk = ~clk;

    // 4. Apply test stimulus
    initial begin
        // Optional: Dump waveforms for GTKWave / Icarus Verilog
        // (Note: Apio manages $dumpfile/$dumpvars automatically during `apio test`)
        // Print signal changes to the consol
        $dumpvars(0, top_v3_tb);

        // Initialize inputs

        // End simulation
        #1000 $finish;
    end

endmodule

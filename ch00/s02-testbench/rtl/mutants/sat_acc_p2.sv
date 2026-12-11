// Saturating accumulator: acc <= clamp(acc + din). See README for the full spec.
module sat_acc #(
    parameter int DW = 8,   // input width (signed)
    parameter int AW = 12   // accumulator width (signed)
) (
    input  logic                 clk,
    input  logic                 rst,   // synchronous, highest priority
    input  logic                 clr,   // synchronous clear, works even when en = 0
    input  logic                 en,
    input  logic signed [DW-1:0] din,
    output logic signed [AW-1:0] acc,
    output logic                 sat    // 1 when this cycle's update was clamped
);
    localparam logic signed [AW:0] MAX = (1 <<< (AW - 1)) - 1;
    localparam logic signed [AW:0] MIN = -(1 <<< (AW - 1));

    logic signed [AW:0] sum;  // one extra bit, so the sum itself cannot overflow
    assign sum = {acc[AW-1], acc} + {{(AW + 1 - DW){din[DW-1]}}, din};

    always_ff @(posedge clk) begin
        if (rst || (clr && en)) begin
            acc <= '0;
            sat <= 1'b0;
        end else if (en) begin
            if (sum > MAX) begin
                acc <= MAX[AW-1:0];
                sat <= 1'b1;
            end else if (sum < MIN) begin
                acc <= MIN[AW-1:0];
                sat <= 1'b1;
            end else begin
                acc <= sum[AW-1:0];
                sat <= 1'b0;
            end
        end else begin
            sat <= 1'b0;
        end
    end
endmodule

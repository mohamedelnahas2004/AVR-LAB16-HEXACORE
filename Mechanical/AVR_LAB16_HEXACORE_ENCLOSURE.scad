// AVR-LAB16 HEXACORE — Parametric 2-Piece Protective Enclosure (mm)
// All coordinates match KiCad PCB origin (0,0) = top-left extrapolated corner.
// Convert PCB Y-down -> OpenSCAD Y-up via: sy = 100 - ky
$fn = 36;

pcb_l = 140.0;
pcb_w = 100.0;
pcb_t = 1.6;
gap   = 2.0;
wall  = 2.5;
floor_t = 2.5;
lid_t   = 2.5;
so_h    = 5.0;
inner_top = 25.0;
inner_l = pcb_l + 2*gap;   // 144.0
inner_w = pcb_w + 2*gap;   // 104.0
outer_l = inner_l + 2*wall;// 149.0
outer_w = inner_w + 2*wall;// 109.0
total_h = floor_t + so_h + pcb_t + inner_top + lid_t; // 36.6
ch_out  = 10.5;
ch_in   = 9.8;
split_z = floor_t + so_h + pcb_t + 1.0; // Split just above PCB top surface

module oct2d(l, w, ch) {
    polygon([
        [ch,0], [l-ch,0], [l,ch], [l,w-ch],
        [l-ch,w], [ch,w], [0,w-ch], [0,ch]
    ]);
}

module pcb_pos(kx, ky) {
    translate([kx, pcb_w - ky, 0]) children();
}

module bottom_shell() {
    difference() {
        // Outer shell
        translate([-(gap+wall), -(gap+wall), 0])
            linear_extrude(split_z) oct2d(outer_l, outer_w, ch_out);
        // Inner hollow
        translate([-gap, -gap, floor_t])
            linear_extrude(split_z + 1) oct2d(inner_l, inner_w, ch_in);
        // J1 DC barrel jack wall slot (center ky=27.15)
        translate([-(gap+wall+1), pcb_w - 27.15 - 6.5, floor_t + so_h + pcb_t - 0.5])
            cube([wall + 3, 13.0, 12.5]);
        // J2 USB-C wall opening (center ky=66.0)
        translate([-(gap+wall+1), pcb_w - 66.0 - 4.8, floor_t + so_h + pcb_t - 0.3])
            cube([wall + 3, 9.6, 4.4]);
        // Outer boot recess pocket around J2
        translate([-(gap+wall+0.5), pcb_w - 66.0 - 6.5, floor_t + so_h + pcb_t - 2.0])
            cube([1.6, 13.0, 7.6]);
    }
    // 4× M3 PCB mounting standoffs (Ø7.0 OD, Ø3.0 hole for M3 heat-set insert or self-tap)
    for (p = [[10.5,10.5],[129.5,10.5],[129.5,89.5],[10.5,89.5]]) {
        translate([p[0], pcb_w - p[1], floor_t])
            difference() {
                cylinder(h=so_h, d=7.0);
                translate([0,0,-0.1]) cylinder(h=so_h+0.2, d=3.0);
            }
    }
}

module top_lid() {
    difference() {
        translate([-(gap+wall), -(gap+wall), split_z])
            linear_extrude(total_h - split_z) oct2d(outer_l, outer_w, ch_out);
        translate([-gap, -gap, split_z - 0.1])
            linear_extrude(total_h - split_z - lid_t + 0.1) oct2d(inner_l, inner_w, ch_in);

        // Side wall continuations for J1 & J2
        translate([-(gap+wall+1), pcb_w - 27.15 - 6.5, split_z - 0.1])
            cube([wall + 3, 13.0, 12.0]);
        translate([-(gap+wall+1), pcb_w - 66.0 - 4.8, split_z - 0.1])
            cube([wall + 3, 9.6, 4.2]);

        // Top-lid cutouts
        zcut = total_h - lid_t - 1.0;
        zh   = lid_t + 2.0;

        // J9 LCD 1x16 socket pass-through slot
        translate([42.5, pcb_w - 11.25, zcut]) cube([43.0, 4.5, zh]);
        // RV1 / RV2 trimmer holes (verify center physically!)
        for (p = [[45.0, 22.5],[35.5, 9.0]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=7.0);
        // SW2 PWR_SEL slide switch
        translate([25.25, pcb_w - 46.7, zcut]) cube([10.5, 6.0, zh]);
        // SW3 8-pos DIP switch window
        translate([51.9, pcb_w - 73.5, zcut]) cube([24.0, 11.0, zh]);
        // Pushbuttons SW1, SW4, SW5, SW6
        for (p = [[45.8,66.8],[83.8,66.8],[94.8,66.8],[105.8,66.8]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=7.0);
        // Headers: J4 JTAG, J3 ISP, J5 I2C, J6 SPI, J7, J8, J10-J13 trough
        translate([101.3, pcb_w - 32.6, zcut]) cube([12.0, 23.0, zh]);
        translate([118.3, pcb_w - 23.8, zcut]) cube([8.0, 10.5, zh]);
        translate([131.75, pcb_w - 42.3, zcut]) cube([5.5, 13.0, zh]);
        translate([131.75, pcb_w - 63.4, zcut]) cube([5.5, 18.0, zh]);
        translate([83.25, pcb_w - 87.25, zcut]) cube([10.5, 5.5, zh]);
        translate([95.25, pcb_w - 87.25, zcut]) cube([10.5, 5.5, zh]);
        translate([16.5, pcb_w - 97.75, zcut]) cube([113.5, 5.5, zh]);
        // LS1 Buzzer sound grille
        for (o = [[0,0],[3.2,0],[-3.2,0],[1.6,2.8],[-1.6,2.8],[1.6,-2.8],[-1.6,-2.8]])
            translate([121.8+o[0], pcb_w - (67.0+o[1]), zcut]) cylinder(h=zh, d=1.8);
        // LED holes D3, D4, D5, D6-D13
        for (p = [[7.0,52.0],[21.0,79.0],[37.5,79.0]])
            translate([p[0], pcb_w - p[1], zcut]) cylinder(h=zh, d=3.4);
        for (i = [0:7])
            translate([41.5 + i*4.9, pcb_w - 87.8, zcut]) cylinder(h=zh, d=3.4);
        // U2 L7805CV cooling vent slots (clear of SW2 slot at ky=40.7)
        for (k = [0:4])
            translate([17.0, pcb_w - (29.9 + k*2.4), zcut]) cube([15.0, 1.4, zh]);
    }
}

PART = "assembly"; // "bottom", "top", "assembly"
if (PART == "bottom") {
    bottom_shell();
} else if (PART == "top") {
    translate([0, 0, total_h]) rotate([180, 0, 0]) top_lid();
} else {
    color("#334155") bottom_shell();
    color("#64748b", 0.72) top_lid();
}

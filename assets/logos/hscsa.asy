// The reference mark has a 400-unit outer diameter, a 130-unit
// vertex radius, and 28-unit nodes.
pen color(int red, int green, int blue) {
    return rgb(red/255.0, green/255.0, blue/255.0);
}

void drawMark(picture target, pen rim, pen edges, pen nodes) {
    fill(target, circle((0,0), 200), rim);
    fill(target, circle((0,0), 190), white);

    pair[] vertices;
    for (int i = 0; i < 6; ++i) {
        vertices.push(130 * dir(60 * i));
    }

    path hexagon = vertices[0];
    for (int i = 1; i < vertices.length; ++i) {
        hexagon = hexagon -- vertices[i];
    }
    draw(target, hexagon -- cycle, edges + linewidth(13));
    draw(target, vertices[0] -- vertices[2] -- vertices[4] -- cycle,
         edges + linewidth(13));

    for (pair vertex : vertices) {
        fill(target, circle(vertex, 28), nodes);
    }
}

picture blue;
drawMark(blue, color(7,134,184), color(129,189,244), color(70,154,230));
shipout("hscsa-blue", blue);

picture purple;
drawMark(purple, color(97,0,255), color(192,145,255), color(162,81,255));
shipout("hscsa-purple", purple);

picture wordmark;
add(wordmark, blue);
label(wordmark, "\scalebox{10}{\textsf{HSCSA}}", (280,0), E, fontsize(24));
shipout("hscsa-wordmark", wordmark);

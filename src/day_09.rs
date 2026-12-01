mod parse_input_file;

use parse_input_file::parse_file;
use std::cmp;

const DAY: u8 = 9;
const SAMPLE_INPUT: &'static str = "7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3";

fn main() {
    assert_eq!(part_one(parse_input(SAMPLE_INPUT.to_string())), 50);
    println!(
        "Solution for part one is: {}",
        part_one(parse_input(parse_file(DAY)))
    );
    assert_eq!(part_two(parse_input(SAMPLE_INPUT.to_string())), 24);
    println!(
        "Solution for part two is: {}",
        part_two(parse_input(parse_file(DAY)))
    );
}

fn parse_input(raw_input: String) -> Vec<(usize, usize)> {
    raw_input
        .lines()
        .filter(|line| !line.is_empty())
        .map(|line| {
            let vector: Vec<usize> = line.split(',').map(|n| n.parse().unwrap()).collect();
            (vector[0], vector[1])
        })
        .collect()
}

fn rectangle_size(a: (usize, usize), b: (usize, usize)) -> usize {
    (cmp::max(a.0, b.0) - cmp::min(a.0, b.0) + 1) * (cmp::max(a.1, b.1) - cmp::min(a.1, b.1) + 1)
}

fn get_rectangle_sizes_sorted_desc(
    input: Vec<(usize, usize)>,
) -> Vec<(usize, (usize, usize), (usize, usize))> {
    let mut sizes: Vec<_> = input
        .iter()
        .enumerate()
        .map(|(i, &a)| {
            input
                .iter()
                .skip(i + 1)
                .map(|&b| (rectangle_size(a, b), a, b))
                .collect::<Vec<(usize, (usize, usize), (usize, usize))>>()
        })
        .flatten()
        .collect();
    sizes.sort_by(|a, b| a.0.cmp(&b.0).reverse());
    sizes
}

fn part_one(input: Vec<(usize, usize)>) -> usize {
    get_rectangle_sizes_sorted_desc(input).first().unwrap().0
}

fn _part_two(input: Vec<(usize, usize)>) -> usize {
    let border: Vec<((usize, usize), (usize, usize))> = (0..input.len())
        .map(|i| (input[i], input[(i + 1) % input.len()]))
        .collect();
    for &(d, a, b) in get_rectangle_sizes_sorted_desc(input).iter() {
        if a == (9, 5) && b == (2, 3) {
            print!("");
            println!("{}", line_is_inside(&border, rectangle_lines(a, b)[0]));
            println!("{}", line_is_inside(&border, rectangle_lines(a, b)[1]));
            println!("{}", line_is_inside(&border, rectangle_lines(a, b)[2]));
            println!("{}", line_is_inside(&border, rectangle_lines(a, b)[3]));
        }
        if rectangle_lines(a, b)
            .iter()
            .all(|&line| line_is_inside(&border, line))
        {
            return d;
        }
    }
    panic!("No rectangle found with all points inside.")
}

fn rectangle_lines(a: (usize, usize), c: (usize, usize)) -> [((usize, usize), (usize, usize)); 4] {
    let b = (a.0, c.1);
    let d = (c.0, a.1);
    [(a, b), (b, c), (c, d), (d, a)]
}

fn line_is_inside(
    border: &Vec<((usize, usize), (usize, usize))>,
    line: ((usize, usize), (usize, usize)),
) -> bool {
    point_is_inside(border, line.0) && point_is_inside(border, line.1)
}

fn point_is_inside(border: &Vec<((usize, usize), (usize, usize))>, point: (usize, usize)) -> bool {
    // border
    //     .iter()
    //     .filter(|&&border_line| lines_intersect(border_line, line))
    //     .count()
    //     % 2
    //     != 0
    let mut count = 0;
    for &border_line in border {
        if lines_intersect(border_line, ((0, point.1), (999999999999, point.1))) {
            count += 1;
        }
    }
    count % 2 != 0
}

fn lines_intersect(
    a: ((usize, usize), (usize, usize)),
    b: ((usize, usize), (usize, usize)),
) -> bool {
    // Overlapping --> no intersection
    let (a1, a2) = a;
    let (b1, b2) = b;
    (a1.0 as f64 + 0.5 <= b2.0 as f64 && b1.0 as f64 <= a2.0 as f64 + 0.5)
        || (a1.1 as f64 + 0.5 <= b2.1 as f64 && b1.1 as f64 <= a2.1 as f64 + 0.5)
}

fn part_two(input: Vec<(usize, usize)>) -> usize {
    let poly = Polygon {
        edges: (0..input.len())
            .map(|i| Edge {
                pt1: Point {
                    x: input[i].0 as f64,
                    y: input[i].1 as f64,
                },
                pt2: Point {
                    x: input[(i + 1) % input.len()].0 as f64,
                    y: input[(i + 1) % input.len()].1 as f64,
                },
            })
            .collect(),
    };
    for &(d, a, b) in get_rectangle_sizes_sorted_desc(input).iter() {
        if rectangle_lines(a, b)
            .iter()
            .all(|&line| pt_in_polygon(&Point { x: line.0.0 as f64, y: line.0.1 as f64 }, &poly))
        {
            return d;
        }
    }

    panic!("No rectangle found with all points inside.")
}

use std::f64;

const _EPS: f64 = 0.00001;
const _MIN: f64 = f64::MIN_POSITIVE;
const _MAX: f64 = f64::MAX;

#[derive(Clone)]
struct Point {
    x: f64,
    y: f64,
}

#[derive(Clone)]
struct Edge {
    pt1: Point,
    pt2: Point,
}

struct Polygon {
    edges: Vec<Edge>, // Polygon has to be created with counter-clockwise coordinates
}

fn pt_in_polygon(pt: &Point, poly: &Polygon) -> bool {
    let count = poly
        .edges
        .iter()
        .filter(|edge| ray_intersect_seg(pt, edge))
        .count();

    count % 2 == 1
}

fn ray_intersect_seg(p: &Point, edge: &Edge) -> bool {
    let mut pt = p.clone();
    let (mut a, mut b): (&Point, &Point) = (&edge.pt1, &edge.pt2);
    if a.y > b.y {
        std::mem::swap(&mut a, &mut b);
    }
    if pt.y == a.y || pt.y == b.y {
        pt.y += _EPS;
    }

    if (pt.y > b.y || pt.y < a.y) || pt.x > a.x.max(b.x) {
        false
    } else if pt.x < a.x.min(b.x) {
        true
    } else {
        let m_red = if (a.x - b.x).abs() > _MIN {
            (b.y - a.y) / (b.x - a.x)
        } else {
            _MAX
        };
        let m_blue = if (a.x - pt.x).abs() > _MIN {
            (pt.y - a.y) / (pt.x - a.x)
        } else {
            _MAX
        };
        m_blue >= m_red
    }
}

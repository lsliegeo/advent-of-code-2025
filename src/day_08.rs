mod parse_input_file;

use parse_input_file::parse_file;
use std::collections::{HashMap, HashSet};

const DAY: u8 = 8;
const SAMPLE_INPUT: &'static str = "162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689";

fn main() {
    assert_eq!(part_one(parse_input(SAMPLE_INPUT.to_string()), 10), 40);
    assert!(part_one(parse_input(parse_file(DAY)), 1000) > 2912);
    println!(
        "Solution for part one is: {}",
        part_one(parse_input(parse_file(DAY)), 1000)
    );
    assert_eq!(part_two(parse_input(SAMPLE_INPUT.to_string())), 25272);
    println!(
        "Solution for part two is: {}",
        part_two(parse_input(parse_file(DAY)))
    );
}

fn parse_input(raw_input: String) -> Vec<(usize, usize, usize)> {
    raw_input
        .lines()
        .filter(|line| !line.is_empty())
        .map(|line| {
            let vector: Vec<usize> = line.split(',').map(|n| n.parse().unwrap()).collect();
            (vector[0], vector[1], vector[2])
        })
        .collect()
}

fn distance(
    (x_1, y_1, z_1): (usize, usize, usize),
    (x_2, y_2, z_2): (usize, usize, usize),
) -> isize {
    ((((x_1 as isize - x_2 as isize).pow(2)
        + (y_1 as isize - y_2 as isize).pow(2)
        + (z_1 as isize - z_2 as isize).pow(2)) as f64)
        .sqrt()
        * 1_000_000_000.) as isize
}

fn part_one(input: Vec<(usize, usize, usize)>, iterations: usize) -> usize {
    // Construct the ordered queue by distance
    let mut pairs: Vec<((usize, usize, usize), (usize, usize, usize))> = Vec::new();
    for (i, &a) in input.iter().enumerate() {
        for &b in input.iter().skip(i + 1) {
            pairs.push((a, b));
        }
    }
    pairs.sort_by(|(a, b), (c, d)| distance(*a, *b).cmp(&distance(*c, *d)));

    // Initialise the groups
    let mut co_to_group: HashMap<(usize, usize, usize), usize> =
        input.iter().enumerate().map(|(i, &co)| (co, i)).collect();
    let mut group_to_cos: HashMap<usize, Vec<(usize, usize, usize)>> = co_to_group
        .iter()
        .map(|(&co, &group)| (group, vec![co]))
        .collect();

    // Merge
    for (a, b) in pairs.iter().take(iterations) {
        let group_a = co_to_group[a];
        let group_b = co_to_group[b];
        if group_a != group_b {
            // Move group b into group a
            for co_of_group_b in group_to_cos[&group_b].clone() {
                co_to_group.insert(co_of_group_b, group_a);
                group_to_cos.entry(group_a).or_default().push(co_of_group_b);
            }
            group_to_cos.get_mut(&group_b).unwrap().clear();
        }
    }

    // Determine the group sizes
    let mut frequencies: Vec<usize> = group_to_cos.values().map(|group| group.len()).collect();
    frequencies.sort();
    frequencies.reverse();

    frequencies[0] * frequencies[1] * frequencies[2]
    // 0
}

fn part_two(input: Vec<(usize, usize, usize)>) -> usize {
    // Construct the ordered queue by distance
    let mut pairs: Vec<((usize, usize, usize), (usize, usize, usize))> = Vec::new();
    for (i, &a) in input.iter().enumerate() {
        for &b in input.iter().skip(i + 1) {
            pairs.push((a, b));
        }
    }
    pairs.sort_by(|(a, b), (c, d)| distance(*a, *b).cmp(&distance(*c, *d)));

    // Initialise the groups
    let mut co_to_group: HashMap<(usize, usize, usize), usize> =
        input.iter().enumerate().map(|(i, &co)| (co, i)).collect();
    let mut group_to_cos: HashMap<usize, Vec<(usize, usize, usize)>> = co_to_group
        .iter()
        .map(|(&co, &group)| (group, vec![co]))
        .collect();
    let mut remaining_groups: HashSet<usize> = input.iter().enumerate().map(|(i, _)| i).collect();

    // Merge
    for (a, b) in pairs.iter() {
        let group_a = co_to_group[a];
        let group_b = co_to_group[b];
        if group_a != group_b {
            // Move group b into group a
            for co_of_group_b in group_to_cos[&group_b].clone() {
                co_to_group.insert(co_of_group_b, group_a);
                group_to_cos.entry(group_a).or_default().push(co_of_group_b);
            }
            group_to_cos.get_mut(&group_b).unwrap().clear();
            remaining_groups.remove(&group_b);

            if remaining_groups.len() == 1 {
                return a.0 * b.0;
            }
        }
    }

    0
}

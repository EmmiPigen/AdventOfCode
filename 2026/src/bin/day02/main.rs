use std::vec;

use advent_of_code_2026::*;
use itertools::Itertools;

fn part_one(line: &String) -> usize {
    let patt = "roygbv";

    // let insn = line.split("").collect::<Vec<&str>>();
    // print_lines(&insn);

    let mut old_inst = 0;
    let mut total_dist = 0;

    for i in line.chars() {
        let mut new_inst = patt.chars().position(|c| c == i).unwrap();

        if new_inst <= old_inst {
            new_inst += 6;
        }
        println!("{new_inst}");
        let dist = new_inst - old_inst;

        total_dist += dist;
        if new_inst >= 6 {
            new_inst -= 6
        }
        old_inst = new_inst
    }

    return total_dist;
}

fn part_two(line: &String) -> usize {
    let patt = "roygbv";

    let mut sorted_line: Vec<char> = line.chars().collect();
    
    sorted_line.sort_by_key(|&c| "rvbgyo".find(c).unwrap_or(usize::MAX));
    println!("{sorted_line:?}");
    
    let mut old_inst = 0;
    let mut total_dist = 0;

    for i in sorted_line {
        let mut new_inst = patt.chars().position(|c| c == i).unwrap();

        if new_inst <= old_inst {
            new_inst += 6;
        }
        println!("{new_inst}");
        let dist = new_inst - old_inst;

        total_dist += dist;
        if new_inst >= 6 {
            new_inst -= 6
        }
        old_inst = new_inst
    }

    return total_dist;
}

fn main() {
    // let line = read_file("src/bin/day02/sample.txt");
    let line = read_file("src/bin/day02/input.txt");

    println!("Part 1: {}", part_one(&line));
    println!("Part 2: {}", part_two(&line));
}

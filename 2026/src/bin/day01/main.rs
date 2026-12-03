use advent_of_code_2026::*;
use std::{collections::BTreeMap, println};

fn part_one(lines: &[&str]) -> Vec<(i32, i32)> {
    let sorted_input = quicksort(lines.to_vec());
    // print_lines(&sorted_input);
    
    let mut freq_map: Vec<(i32, i32)> = Vec::new();
    
    let mut count = 1;
    for i in 1..(sorted_input.len()) {
      if sorted_input[i] == sorted_input[i - 1] {
        count += 1
      } else {
        freq_map.push((count, sorted_input[i - 1].parse::<i32>().unwrap()));
        count = 1;
      }
    }
    
    freq_map.sort(); // Got lazy, kinda, could have do a sort myself but im already behind on the days
    
    // for (count, id) in &freq_map {
    //   println!("{id}: {count}");
    // }
    
    let res: i32 = freq_map.iter().rev().take(3).map(|&(_count, id)| id).product();
    
    println!("Three most common ID's multiplied together: {res}");  
    
    return freq_map;
}


fn part_two(freq_map: Vec<(i32, i32)>) {
    let res: i32 = freq_map.iter().take(3).map(|&(_count, id)| id).product();
    println!("Three least common ID's multiplied together: {res}");  
  
}

fn main() {
    let input = read_file("src/bin/day01/input.txt");
    let lines = parse_lines(&input);
    // print_lines(&lines);
    let freq_map = part_one(&lines);
    part_two(freq_map);
    
    
}

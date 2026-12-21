//! CLI: ep02-authz POLICY.tsv CASES.tsv prints "id<TAB>decision<TAB>reason" per case,
//! exactly as python/authz.py does. SPDX-License-Identifier: Apache-2.0
use std::{env, fs, process::ExitCode};

fn main() -> ExitCode {
    let args: Vec<String> = env::args().collect();
    if args.len() != 3 {
        eprintln!("usage: ep02-authz POLICY.tsv CASES.tsv");
        return ExitCode::from(2);
    }
    let policy = fs::read_to_string(&args[1]).expect("read policy");
    let rules = match ep02_authz::load_policy(&policy) {
        Ok(rules) => rules,
        Err(ep02_authz::PolicyError(message)) => {
            eprintln!("policy refused: {message}");
            return ExitCode::from(2);
        }
    };
    let cases = fs::read_to_string(&args[2]).expect("read cases");
    for fields in ep02_authz::read_cases(&cases) {
        let (decision, reason) = ep02_authz::decide(&rules, &fields[1], &fields[2], &fields[3]);
        println!("{}\t{}\t{}", fields[0], decision, reason);
    }
    ExitCode::SUCCESS
}

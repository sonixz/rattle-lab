//! A minimal file authorization engine (EP02 experiment, Rust version).
//!
//! Same rules as python/authz.py, line for line: deny overrides allow, no matching
//! rule means deny, and a path that is not a clean absolute path is denied.
//! Standard library only. SPDX-License-Identifier: Apache-2.0

pub const ACTIONS: [&str; 3] = ["read", "write", "delete"];

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Rule {
    pub allow: bool,
    pub principal: String,
    pub action: String,
    pub prefix: Vec<String>,
}

#[derive(Debug, PartialEq, Eq)]
pub struct PolicyError(pub String);

/// Split an absolute path into segments, or return None if it is not clean.
pub fn parse_path(path: &str) -> Option<Vec<String>> {
    if !path.starts_with('/') {
        return None;
    }
    if path == "/" {
        return Some(Vec::new());
    }
    let mut segments = Vec::new();
    for segment in path[1..].split('/') {
        if segment.is_empty() || segment.contains('\\') || segment.contains('\0') {
            return None;
        }
        if segment == "." || segment == ".." {
            // MUTANT:M3
            return None;
        }
        segments.push(segment.to_string());
    }
    Some(segments)
}

/// True if the rule's prefix covers the path, by whole segments.
pub fn covers(prefix: &[String], segments: &[String]) -> bool {
    segments.len() >= prefix.len() && segments[..prefix.len()] == *prefix // MUTANT:M2
}

pub fn load_policy(text: &str) -> Result<Vec<Rule>, PolicyError> {
    let mut rules = Vec::new();
    for (index, line) in text.lines().enumerate() {
        let number = index + 1;
        if line.trim().is_empty() || line.starts_with('#') {
            continue;
        }
        let fields: Vec<&str> = line.split('\t').collect();
        if fields.len() != 4 {
            return Err(PolicyError(format!(
                "line {number}: expected 4 tab-separated fields"
            )));
        }
        let (effect, principal, action, prefix) = (fields[0], fields[1], fields[2], fields[3]);
        let allow = match effect {
            "allow" => true,
            "deny" => false,
            _ => {
                return Err(PolicyError(format!(
                    "line {number}: unknown effect {effect:?}"
                )))
            }
        };
        if principal.is_empty() {
            return Err(PolicyError(format!("line {number}: empty principal")));
        }
        if action != "*" && !ACTIONS.contains(&action) {
            return Err(PolicyError(format!(
                "line {number}: unknown action {action:?}"
            )));
        }
        let Some(segments) = parse_path(prefix) else {
            return Err(PolicyError(format!(
                "line {number}: prefix is not a clean absolute path"
            )));
        };
        rules.push(Rule {
            allow,
            principal: principal.to_string(),
            action: action.to_string(),
            prefix: segments,
        });
    }
    Ok(rules)
}

/// Return (decision, reason) for one request.
pub fn decide(rules: &[Rule], principal: &str, action: &str, path: &str) -> (String, String) {
    if !ACTIONS.contains(&action) {
        return ("deny".into(), "invalid-action".into());
    }
    let Some(segments) = parse_path(path) else {
        return ("deny".into(), "invalid-path".into());
    };
    let mut first_deny: Option<usize> = None;
    let mut first_allow: Option<usize> = None;
    for (index, rule) in rules.iter().enumerate() {
        let index = index + 1;
        if rule.principal != "*" && rule.principal != principal {
            continue;
        }
        if rule.action != "*" && rule.action != action {
            continue;
        }
        if !covers(&rule.prefix, &segments) {
            continue;
        }
        if !rule.allow && first_deny.is_none() {
            first_deny = Some(index);
        }
        if rule.allow && first_allow.is_none() {
            first_allow = Some(index);
        }
        // MUTANT:M1
    }
    if let Some(index) = first_deny {
        return ("deny".into(), format!("deny-rule:{index}"));
    }
    if let Some(index) = first_allow {
        return ("allow".into(), format!("allow-rule:{index}"));
    }
    ("deny".into(), "no-matching-rule".into())
}

/// Lines of a cases file, comments and blank lines left out, split on tabs.
pub fn read_cases(text: &str) -> Vec<Vec<String>> {
    text.lines()
        .filter(|line| !line.trim().is_empty() && !line.starts_with('#'))
        .map(|line| line.split('\t').map(str::to_string).collect())
        .collect()
}

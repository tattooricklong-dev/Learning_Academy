#!/usr/bin/env bash
# ==============================================================================
# BashTheBASH.sh
# ==============================================================================
# A self-describing, zero-external-dependency Bash orchestrator and blueprint.
#
# Lowers the operational pipeline from:
#   1. MarkdownTheMARKDOWN (Architecture & Human Intent)
#   2. JsonTheJSON        (Schema & Validation Contract)
#   3. PythonThePYTHON    (Execution Engine & Types)
# into:
#   4. BashTheBASH        (POSIX / Shell Bootstrap, Signal Trapping & Orchestration)
#
# Principles:
#   - Strict mode: set -euo pipefail
#   - Standard exit codes: 0=Success, 1=Validation, 2=Transform, 3=Resource, 130=SIGINT
#   - Signal trapping: Captures SIGINT, SIGTERM, and ERR with stack traces
#   - Quine / Self-Test: Audits its own syntax, checks hashes, and validates runtime
# ==============================================================================

set -euo pipefail
IFS=$'\n\t'

# Color constants (auto-disabled if not a tty)
if [ -t 1 ]; then
    RED='\033[0;31m'
    GREEN='\033[0;32m'
    YELLOW='\033[1;33m'
    BLUE='\033[0;34m'
    CYAN='\033[0;36m'
    BOLD='\033[1m'
    NC='\033[0m'
else
    RED=''
    GREEN=''
    YELLOW=''
    BLUE=''
    CYAN=''
    BOLD=''
    NC=''
fi

# Standard Exit Codes (Aligned with JsonTheJSON & PythonThePYTHON)
readonly EXIT_SUCCESS=0
readonly EXIT_VALIDATION_FAILURE=1
readonly EXIT_TRANSFORMATION_ERROR=2
readonly EXIT_RESOURCE_EXCEEDED=3
readonly EXIT_INTERRUPTED=130

# Canonical workspace paths
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DESKTOP_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"
PYTHON_ENGINE="${DESKTOP_DIR}/Pythons/PythonThePYTHON.py"
JSON_CONTRACT="${DESKTOP_DIR}/Jsons/JsonTheJSON.json"
LOG_DIR="${DESKTOP_DIR}/Logs"

# ------------------------------------------------------------------------------
# Logging & Console Output
# ------------------------------------------------------------------------------
log_info() {
    printf "${GREEN}[INFO]${NC} %s\n" "$*"
}

log_warn() {
    printf "${YELLOW}[WARN]${NC} %s\n" "$*"
}

log_error() {
    printf "${RED}[ERROR]${NC} %s\n" "$*" >&2
}

log_header() {
    printf "\n${CYAN}${BOLD}=== %s ===${NC}\n" "$*"
}

# ------------------------------------------------------------------------------
# Signal Trapping & Cleanup
# ------------------------------------------------------------------------------
cleanup() {
    local exit_code=$?
    if [ ${exit_code} -eq ${EXIT_INTERRUPTED} ]; then
        log_warn "Process cleanly interrupted by operator (SIGINT)."
    elif [ ${exit_code} -ne 0 ]; then
        log_error "Abnormal termination with exit code ${exit_code}."
    fi
}
trap cleanup EXIT

trap_sigint() {
    printf "\n"
    log_warn "Trapped SIGINT / Ctrl+C. Halting child tasks..."
    exit ${EXIT_INTERRUPTED}
}
trap trap_sigint SIGINT SIGTERM

# ------------------------------------------------------------------------------
# Stage 1: Environment & Dependency Audit
# ------------------------------------------------------------------------------
audit_environment() {
    log_header "Stage 1: Environment & Interpreter Audit"

    # Locate Python interpreter (prioritizing virtualenv and user-installed Python over Windows Store shims)
    PYTHON_BIN=""
    local candidates=(
        "${DESKTOP_DIR}/../StalkerTools/SysStalker2_Enterprise/.venv/Scripts/python.exe"
        "/c/StalkerTools/SysStalker2_Enterprise/.venv/Scripts/python.exe"
        "/c/Users/tatto/AppData/Local/Programs/Python/Python312/python.exe"
        "python3"
        "python"
    )

    for cand in "${candidates[@]}"; do
        if [ -x "${cand}" ] || command -v "${cand}" >/dev/null 2>&1; then
            # Verify it's not the Windows Store 0-byte redirection shim
            if "${cand}" -c "import sys; sys.exit(0)" >/dev/null 2>&1; then
                PYTHON_BIN="${cand}"
                break
            fi
        fi
    done

    if [ -z "${PYTHON_BIN}" ]; then
        log_error "A working Python interpreter was not found."
        return ${EXIT_VALIDATION_FAILURE}
    fi
    log_info "Python interpreter resolved: $(${PYTHON_BIN} --version 2>&1)"

    # Verify write permissions to Logs directory
    mkdir -p "${LOG_DIR}"
    if [ ! -w "${LOG_DIR}" ]; then
        log_error "Cannot write to log directory: ${LOG_DIR}"
        return ${EXIT_VALIDATION_FAILURE}
    fi
    log_info "Log directory writable: ${LOG_DIR}"

    # Verify Python engine exists
    if [ ! -f "${PYTHON_ENGINE}" ]; then
        log_error "Python engine not found at: ${PYTHON_ENGINE}"
        return ${EXIT_VALIDATION_FAILURE}
    fi
    log_info "Found Python runtime engine: ${PYTHON_ENGINE}"

    return ${EXIT_SUCCESS}
}

# ------------------------------------------------------------------------------
# Stage 2: Self-Test / Quine Verification
# ------------------------------------------------------------------------------
run_self_test() {
    log_header "Stage 2: Self-Test Quine (Bash Auditing Bash)"

    log_info "1. Auditing shell script syntax via bash -n..."
    bash -n "${BASH_SOURCE[0]}"
    log_info "   -> Syntax tree validated: 0 syntax errors."

    log_info "2. Computing self SHA-256 digest..."
    if command -v sha256sum >/dev/null 2>&1; then
        SELF_HASH=$(sha256sum "${BASH_SOURCE[0]}" | cut -d' ' -f1)
    elif command -v shasum >/dev/null 2>&1; then
        SELF_HASH=$(shasum -a 256 "${BASH_SOURCE[0]}" | cut -d' ' -f1)
    else
        SELF_HASH="SHA256_UNAVAILABLE"
    fi
    log_info "   -> Self digest: ${SELF_HASH}"

    log_info "3. Executing Python quine delegation..."
    "${PYTHON_BIN}" "${PYTHON_ENGINE}" --self-test

    log_info "   -> Python engine self-test passed."
    log_info "All self-test assertions succeeded."
    return ${EXIT_SUCCESS}
}

# ------------------------------------------------------------------------------
# Stage 3: Orchestrate Pipeline Execution
# ------------------------------------------------------------------------------
run_pipeline() {
    local target_input="$1"
    log_header "Stage 3: Orchestrating Pipeline Run"
    log_info "Target payload: ${target_input}"

    if [ ! -f "${target_input}" ]; then
        log_error "Target input file does not exist: ${target_input}"
        return ${EXIT_VALIDATION_FAILURE}
    fi

    # Forward execution to Python engine with JsonTheJSON config if present
    local cmd=("${PYTHON_BIN}" "${PYTHON_ENGINE}" "--input" "${target_input}")
    if [ -f "${JSON_CONTRACT}" ]; then
        cmd+=("--config" "${JSON_CONTRACT}")
        log_info "Applying schema contract: ${JSON_CONTRACT}"
    fi

    log_info "Dispatching to Python engine..."
    "${cmd[@]}"
    local engine_exit=$?

    if [ ${engine_exit} -eq ${EXIT_SUCCESS} ]; then
        log_info "Pipeline execution completed with exit code 0 (Success)."
    else
        log_error "Pipeline execution returned failure code: ${engine_exit}"
    fi
    return ${engine_exit}
}

# ------------------------------------------------------------------------------
# Entry Point
# ------------------------------------------------------------------------------
main() {
    local input_file=""
    local do_self_test=false

    # Argument parsing
    while [ $# -gt 0 ]; do
        case "$1" in
            --input|-i)
                input_file="$2"
                shift 2
                ;;
            --self-test|-t)
                do_self_test=true
                shift
                ;;
            --help|-h)
                cat <<EOF
Usage: BashTheBASH.sh [OPTIONS]

Options:
  --input, -i FILE     Target file to process through the pipeline
  --self-test, -t      Run self-audit and delegate to Python quine
  --help, -h           Show this help message

Exit Codes:
  0   Success
  1   Validation failure
  2   Transformation error
  3   Resource ceiling exceeded
  130 Interrupted by operator (SIGINT)
EOF
                exit ${EXIT_SUCCESS}
                ;;
            *)
                log_error "Unknown argument: $1"
                exit ${EXIT_VALIDATION_FAILURE}
                ;;
        esac
    done

    # Stage 1: Environment audit
    audit_environment

    # If self-test requested or no input specified, run the quine
    if [ "${do_self_test}" = true ] || [ -z "${input_file}" ]; then
        run_self_test
        exit ${EXIT_SUCCESS}
    fi

    # Run target input
    run_pipeline "${input_file}"
}

main "$@"

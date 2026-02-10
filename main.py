"""Sample app using backline-simple-logger from JFrog Artifactory."""

from simple_logger import info, debug, warning, error

def main():
    info("Application started!")
    debug("This is a debug message")
    warning("Watch out!")
    error("Something went wrong!")
    info("Application finished.")

if __name__ == "__main__":
    main()

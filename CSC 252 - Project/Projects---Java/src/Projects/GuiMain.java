package Projects;

/**
 * Fallback GuiMain for environments without JavaFX available.
 * This class intentionally does not depend on JavaFX so the project
 * can compile and run using the console Main. It delegates to
 * `Main.main` so users can still run the program.
 */
public class GuiMain {
    public static void main(String[] args) {
        System.out.println("JavaFX not available in this environment. Running console Main instead.");
        // Delegate to the console Main implementation
        Main.main(args);
    }
}

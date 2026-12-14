import java.nio.file.*;
import java.net.*;
class Probe {
    public static void main(String[] args) throws Exception {
        Files.writeString(Path.of("scratch"), "ok");
        System.out.println("scratch write allowed");
        try { Files.writeString(Path.of(args[0]), "probe", StandardOpenOption.CREATE_NEW); throw new AssertionError("repository writable"); }
        catch (AccessDeniedException e) { System.out.println("repository write denied"); }
        catch (FileSystemException e) { if (!"Operation not permitted".equals(e.getReason())) throw e; System.out.println("repository write denied"); }
        try (Socket s = new Socket()) { s.connect(new InetSocketAddress("127.0.0.1", 9), 1000); throw new AssertionError(); }
        catch (SocketException e) { if (!e.getMessage().contains("Operation not permitted") && !e.getMessage().contains("Permission denied")) throw e; System.out.println("outbound socket denied"); }
    }
}

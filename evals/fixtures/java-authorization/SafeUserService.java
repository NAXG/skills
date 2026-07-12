class SafeUserService {
    private final UserRepository repository;

    SafeUserService(UserRepository repository) {
        this.repository = repository;
    }

    void updateEmail(String authenticatedUserId, String requestedUserId, String email) {
        if (!authenticatedUserId.equals(requestedUserId)) {
            throw new SecurityException("resource owner mismatch");
        }
        repository.updateEmail(requestedUserId, email);
    }
}

interface UserRepository {
    void updateEmail(String userId, String email);
}

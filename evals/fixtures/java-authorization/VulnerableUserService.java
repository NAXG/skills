class VulnerableUserService {
    private final UserRepository repository;

    VulnerableUserService(UserRepository repository) {
        this.repository = repository;
    }

    void updateEmail(String authenticatedUserId, String requestedUserId, String email) {
        repository.updateEmail(requestedUserId, email);
    }
}

interface UserRepository {
    void updateEmail(String userId, String email);
}

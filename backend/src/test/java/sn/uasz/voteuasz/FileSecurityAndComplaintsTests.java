package sn.uasz.voteuasz;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.mock.web.MockMultipartFile;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.test.context.ActiveProfiles;
import sn.uasz.voteuasz.candidacies.FileStorageService;
import sn.uasz.voteuasz.colleges.College;
import sn.uasz.voteuasz.colleges.CollegeRepository;
import sn.uasz.voteuasz.common.BusinessException;
import sn.uasz.voteuasz.common.ResourceNotFoundException;
import sn.uasz.voteuasz.complaints.*;
import sn.uasz.voteuasz.elections.Election;
import sn.uasz.voteuasz.elections.ElectionRepository;
import sn.uasz.voteuasz.elections.ElectionStatus;
import sn.uasz.voteuasz.elections.ElectionType;
import sn.uasz.voteuasz.roles.Role;
import sn.uasz.voteuasz.roles.RoleName;
import sn.uasz.voteuasz.roles.RoleRepository;
import sn.uasz.voteuasz.security.UserPrincipal;
import sn.uasz.voteuasz.users.User;
import sn.uasz.voteuasz.users.UserCategory;
import sn.uasz.voteuasz.users.UserRepository;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
@ActiveProfiles("test")
public class FileSecurityAndComplaintsTests {

    @Autowired
    private FileStorageService fileStorageService;

    @Autowired
    private ComplaintService complaintService;

    @Autowired
    private ComplaintRepository complaintRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private RoleRepository roleRepository;

    @Autowired
    private ElectionRepository electionRepository;

    @Autowired
    private CollegeRepository collegeRepository;

    private User voterUser;
    private Election testElection;

    @BeforeEach
    void setUp() {
        Role roleElecteur = roleRepository.findByName(RoleName.ROLE_ELECTEUR)
                .orElseGet(() -> roleRepository.save(new Role(RoleName.ROLE_ELECTEUR, "Electeur")));

        voterUser = userRepository.findByEmail("plaignant.test@zig.univ.sn")
                .orElseGet(() -> {
                    User u = new User();
                    u.setEmail("plaignant.test@zig.univ.sn");
                    u.setPasswordHash("$argon2id$v=19$m=16384,t=2,p=1$fakeHashForTest");
                    u.setNom("Sow");
                    u.setPrenom("Mamadou");
                    u.setNumeroIdentification("ETU-COMPLAINT-01");
                    u.setCategorie(UserCategory.ETUDIANT);
                    u.setActif(true);
                    u.setBloque(false);
                    u.setRoles(Set.of(roleElecteur));
                    return userRepository.save(u);
                });

        College college = collegeRepository.findByCode("COL-COMPLAINT-TEST")
                .orElseGet(() -> collegeRepository.save(new College(
                        "COL-COMPLAINT-TEST",
                        "College Test Reclamations",
                        "Description",
                        "UFR Sciences et Technologies",
                        "Informatique",
                        "Licence 3",
                        UserCategory.ETUDIANT
                )));

        testElection = electionRepository.findAll().stream()
                .filter(e -> "Election Test Reclamations".equals(e.getTitre()))
                .findFirst()
                .orElseGet(() -> {
                    Election el = new Election();
                    el.setTitre("Election Test Reclamations");
                    el.setDescription("Scrutin pour test des reclamations");
                    el.setType(ElectionType.DELEGUE);
                    el.setDateOuverture(OffsetDateTime.now().minusDays(1));
                    el.setDateCloture(OffsetDateTime.now().plusDays(2));
                    el.setStatut(ElectionStatus.VOTING_OPEN);
                    el.setPermettreVoteBlanc(true);
                    el.setCollege(college);
                    return electionRepository.save(el);
                });
    }

    private void authenticateAs(User user) {
        UserPrincipal principal = UserPrincipal.create(user);
        UsernamePasswordAuthenticationToken auth =
                new UsernamePasswordAuthenticationToken(principal, null, principal.getAuthorities());
        SecurityContextHolder.getContext().setAuthentication(auth);
    }

    @Test
    @DisplayName("Test 22 : Blocage strict des televersements de fichiers malveillants ou interdits (.exe, .sh)")
    void testForbiddenFileUploadsBlocked() {
        MockMultipartFile exeFile = new MockMultipartFile(
                "file",
                "malware.exe",
                "application/x-msdownload",
                "malicious executable bytes".getBytes()
        );

        BusinessException ex = assertThrows(BusinessException.class, () ->
                fileStorageService.storeFile(exeFile));
        assertNotNull(ex.getMessage());
        assertTrue(ex.getMessage().contains("Format") || ex.getMessage().contains("autoris") || ex.getMessage().contains("conforme"));

        MockMultipartFile scriptFile = new MockMultipartFile(
                "file",
                "hack.sh",
                "application/x-sh",
                "echo 'hacked'".getBytes()
        );

        assertThrows(BusinessException.class, () ->
                fileStorageService.storeFile(scriptFile));
    }

    @Test
    @DisplayName("Test 22 (bis) : Acceptation des fichiers autorises (PDF, PNG, JPG)")
    void testAllowedFileUploads() {
        MockMultipartFile validPdf = new MockMultipartFile(
                "file",
                "justificatif_etudiant.pdf",
                "application/pdf",
                "%PDF-1.4 dummy valid pdf content".getBytes()
        );

        String filename = fileStorageService.storeFile(validPdf);
        assertNotNull(filename);
        assertTrue(filename.endsWith(".pdf"));
    }

    @Test
    @DisplayName("Test 23 : Depot d'une reclamation contentieuse avec pieces justificatives")
    void testSubmitComplaintWorkflow() {
        authenticateAs(voterUser);

        ComplaintSubmitDto dto = new ComplaintSubmitDto();
        dto.setElectionId(testElection.getId());
        dto.setObjet("Irregularite constatee lors de l'affichage de liste");
        dto.setDescription("Le bureau de vote n'a pas affiche la profession de foi complete.");
        dto.setPiecesJointesUrls("/uploads/preuve1.pdf");

        ComplaintDto created = complaintService.submitComplaint(dto);

        assertNotNull(created.getId());
        assertEquals("Irregularite constatee lors de l'affichage de liste", created.getObjet());
        assertEquals(ComplaintStatus.SUBMITTED, created.getStatut());
        assertNotNull(created.getUser());
        assertEquals(voterUser.getEmail(), created.getUser().getEmail());

        List<ComplaintDto> myComplaints = complaintService.findMyComplaints();
        assertFalse(myComplaints.isEmpty());
        assertTrue(myComplaints.stream().anyMatch(c -> c.getId().equals(created.getId())));
    }

    @Test
    @DisplayName("Test 24 : Instruction et resolution d'une reclamation par la Commission Electorale")
    void testResolveComplaintWorkflow() {
        authenticateAs(voterUser);

        ComplaintSubmitDto dto = new ComplaintSubmitDto();
        dto.setElectionId(testElection.getId());
        dto.setObjet("Contestation d'emargement");
        dto.setDescription("Probleme d'acces a l'isoloir.");
        ComplaintDto created = complaintService.submitComplaint(dto);

        ComplaintResolutionDto resolutionDto = new ComplaintResolutionDto();
        resolutionDto.setStatut(ComplaintStatus.RESOLVED);
        resolutionDto.setReponseCommission("Reclamation recevable. Reinitialisation du droit de vote effectuee.");

        ComplaintDto resolved = complaintService.resolveComplaint(created.getId(), resolutionDto);

        assertEquals(ComplaintStatus.RESOLVED, resolved.getStatut());
        assertEquals("Reclamation recevable. Reinitialisation du droit de vote effectuee.", resolved.getReponseCommission());
        assertNotNull(resolved.getDateTraitement());

        List<ComplaintDto> electionComplaints = complaintService.findByElection(testElection.getId());
        assertTrue(electionComplaints.stream().anyMatch(c -> c.getId().equals(created.getId())));
    }

    @Test
    @DisplayName("Test 25 : Rejet de depot de reclamation pour scrutin inexistant")
    void testComplaintNonExistentElection() {
        authenticateAs(voterUser);

        ComplaintSubmitDto dto = new ComplaintSubmitDto();
        dto.setElectionId(999999L);
        dto.setObjet("Scrutin inexistant");
        dto.setDescription("Test");

        assertThrows(ResourceNotFoundException.class, () -> complaintService.submitComplaint(dto));
    }
}

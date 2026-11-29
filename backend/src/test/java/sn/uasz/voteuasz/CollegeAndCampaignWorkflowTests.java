package sn.uasz.voteuasz;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.test.context.ActiveProfiles;
import sn.uasz.voteuasz.campaigns.CampaignContent;
import sn.uasz.voteuasz.campaigns.CampaignService;
import sn.uasz.voteuasz.candidacies.*;
import sn.uasz.voteuasz.colleges.College;
import sn.uasz.voteuasz.colleges.CollegeDto;
import sn.uasz.voteuasz.colleges.CollegeRepository;
import sn.uasz.voteuasz.colleges.CollegeService;
import sn.uasz.voteuasz.common.BusinessException;
import sn.uasz.voteuasz.common.ResourceNotFoundException;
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
import sn.uasz.voteuasz.voting.ReceiptVerificationDto;
import sn.uasz.voteuasz.voting.VotingService;

import java.time.OffsetDateTime;
import java.util.List;
import java.util.Set;

import static org.junit.jupiter.api.Assertions.*;

@SpringBootTest
@ActiveProfiles("test")
public class CollegeAndCampaignWorkflowTests {

    @Autowired
    private CollegeService collegeService;

    @Autowired
    private CollegeRepository collegeRepository;

    @Autowired
    private CampaignService campaignService;

    @Autowired
    private CandidacyRepository candidacyRepository;

    @Autowired
    private ElectionRepository electionRepository;

    @Autowired
    private UserRepository userRepository;

    @Autowired
    private RoleRepository roleRepository;

    @Autowired
    private VotingService votingService;

    private User candidateUser;
    private User otherUser;
    private Election testElection;
    private Candidacy validatedCandidacy;
    private Candidacy pendingCandidacy;

    @BeforeEach
    void setUp() {
        Role roleCandidat = roleRepository.findByName(RoleName.ROLE_CANDIDAT)
                .orElseGet(() -> roleRepository.save(new Role(RoleName.ROLE_CANDIDAT, "Candidat")));
        Role roleElecteur = roleRepository.findByName(RoleName.ROLE_ELECTEUR)
                .orElseGet(() -> roleRepository.save(new Role(RoleName.ROLE_ELECTEUR, "Electeur")));

        candidateUser = userRepository.findByEmail("candidat.campagne@zig.univ.sn")
                .orElseGet(() -> {
                    User u = new User();
                    u.setEmail("candidat.campagne@zig.univ.sn");
                    u.setPasswordHash("$argon2id$v=19$m=16384,t=2,p=1$fakeHash");
                    u.setNom("Diallo");
                    u.setPrenom("Amadou");
                    u.setNumeroIdentification("ETU-CAMP-01");
                    u.setCategorie(UserCategory.ETUDIANT);
                    u.setActif(true);
                    u.setBloque(false);
                    u.setRoles(Set.of(roleCandidat, roleElecteur));
                    return userRepository.save(u);
                });

        otherUser = userRepository.findByEmail("autre.etudiant@zig.univ.sn")
                .orElseGet(() -> {
                    User u = new User();
                    u.setEmail("autre.etudiant@zig.univ.sn");
                    u.setPasswordHash("$argon2id$v=19$m=16384,t=2,p=1$fakeHash");
                    u.setNom("Ba");
                    u.setPrenom("Aissatou");
                    u.setNumeroIdentification("ETU-CAMP-02");
                    u.setCategorie(UserCategory.ETUDIANT);
                    u.setActif(true);
                    u.setBloque(false);
                    u.setRoles(Set.of(roleElecteur));
                    return userRepository.save(u);
                });

        College college = collegeRepository.findByCode("COL-CAMP-TEST")
                .orElseGet(() -> collegeRepository.save(new College(
                        "COL-CAMP-TEST",
                        "College Test Campagne",
                        "Description",
                        "UFR Sciences et Technologies",
                        "Informatique",
                        "Licence 3",
                        UserCategory.ETUDIANT
                )));

        testElection = electionRepository.findAll().stream()
                .filter(e -> "Election Test Campagne".equals(e.getTitre()))
                .findFirst()
                .orElseGet(() -> {
                    Election el = new Election();
                    el.setTitre("Election Test Campagne");
                    el.setDescription("Scrutin de test campagne");
                    el.setType(ElectionType.DELEGUE);
                    el.setDateOuverture(OffsetDateTime.now().minusDays(1));
                    el.setDateCloture(OffsetDateTime.now().plusDays(2));
                    el.setStatut(ElectionStatus.VOTING_OPEN);
                    el.setPermettreVoteBlanc(true);
                    el.setCollege(college);
                    return electionRepository.save(el);
                });

        validatedCandidacy = candidacyRepository.findAll().stream()
                .filter(c -> c.getCandidat().getId().equals(candidateUser.getId()) && c.getElection().getId().equals(testElection.getId()))
                .findFirst()
                .orElseGet(() -> {
                    Candidacy c = new Candidacy();
                    c.setCandidat(candidateUser);
                    c.setElection(testElection);
                    c.setProfessionFoi("Pour une UASZ moderne et connectee");
                    c.setBiographie("Etudiant L3");
                    c.setStatut(CandidacyStatus.VALIDATED);
                    c.setDateSoumission(OffsetDateTime.now().minusDays(2));
                    c.setDateDecision(OffsetDateTime.now().minusDays(1));
                    return candidacyRepository.save(c);
                });

        pendingCandidacy = candidacyRepository.findAll().stream()
                .filter(c -> c.getCandidat().getId().equals(otherUser.getId()) && c.getElection().getId().equals(testElection.getId()))
                .findFirst()
                .orElseGet(() -> {
                    Candidacy c = new Candidacy();
                    c.setCandidat(otherUser);
                    c.setElection(testElection);
                    c.setProfessionFoi("En attente de validation");
                    c.setBiographie("Autre etudiant");
                    c.setStatut(CandidacyStatus.SUBMITTED);
                    c.setDateSoumission(OffsetDateTime.now().minusHours(2));
                    return candidacyRepository.save(c);
                });
    }

    private void authenticateAs(User user) {
        UserPrincipal principal = UserPrincipal.create(user);
        UsernamePasswordAuthenticationToken auth =
                new UsernamePasswordAuthenticationToken(principal, null, principal.getAuthorities());
        SecurityContextHolder.getContext().setAuthentication(auth);
    }

    @Test
    @DisplayName("Test 26 : Cycle de gestion des colleges electoraux (creation, doublon, recherche, mise a jour, suppression)")
    void testCollegeManagementLifecycle() {
        String uniqueCode = "COL-AUTO-" + System.currentTimeMillis();

        CollegeDto newCollege = new CollegeDto();
        newCollege.setCode(uniqueCode);
        newCollege.setNom("College Test Automatise");
        newCollege.setDescription("Description college auto");
        newCollege.setUfr("UFR Sante");
        newCollege.setDepartement("Medecine");
        newCollege.setNiveau("Doctorat 1");
        newCollege.setCategorie(UserCategory.ETUDIANT);

        CollegeDto created = collegeService.create(newCollege);
        assertNotNull(created.getId());
        assertEquals(uniqueCode, created.getCode());

        // Test unicite du code
        CollegeDto duplicate = new CollegeDto();
        duplicate.setCode(uniqueCode);
        duplicate.setNom("Doublon");
        assertThrows(BusinessException.class, () -> collegeService.create(duplicate));

        // Test consultation
        CollegeDto fetched = collegeService.findById(created.getId());
        assertEquals("College Test Automatise", fetched.getNom());

        List<CollegeDto> all = collegeService.findAll();
        assertTrue(all.stream().anyMatch(c -> c.getCode().equals(uniqueCode)));

        // Test modification
        created.setNom("College Test Modifie");
        CollegeDto updated = collegeService.update(created.getId(), created);
        assertEquals("College Test Modifie", updated.getNom());

        // Test suppression
        collegeService.delete(created.getId());
        assertThrows(ResourceNotFoundException.class, () -> collegeService.findById(created.getId()));
    }

    @Test
    @DisplayName("Test 27 : Publication de contenu de campagne par un candidat valide et consultation")
    void testPublishCampaignContentSuccessfully() {
        authenticateAs(candidateUser);

        CampaignContent content = campaignService.publishContent(
                validatedCandidacy.getId(),
                "Mon Programme pour le Campus",
                "Nous proposons l'elargissement de la bande passante WiFi et l'ouverture 24h de la BU.",
                "https://cdn.uasz.sn/programme_amadou.pdf",
                "PDF"
        );

        assertNotNull(content.getId());
        assertEquals("Mon Programme pour le Campus", content.getTitre());
        assertEquals("APPROVED", content.getStatutModeration());

        List<CampaignContent> list = campaignService.findByCandidacy(validatedCandidacy.getId());
        assertFalse(list.isEmpty());
        assertTrue(list.stream().anyMatch(c -> c.getId().equals(content.getId())));
    }

    @Test
    @DisplayName("Test 28 : Rejet IDOR de publication de campagne sur une candidature d'autrui")
    void testCampaignIdorProtection() {
        // otherUser tente de publier sur la candidature de candidateUser
        authenticateAs(otherUser);

        BusinessException ex = assertThrows(BusinessException.class, () ->
                campaignService.publishContent(
                        validatedCandidacy.getId(),
                        "Tentative de piratage de campagne",
                        "Texte frauduleux",
                        null,
                        "TEXT"
                ));
        assertTrue(ex.getMessage().contains("vous ne pouvez publier de contenu de campagne que pour votre propre candidature"));
    }

    @Test
    @DisplayName("Test 29 : Rejet de publication de campagne si la candidature n'est pas encore validee par la commission")
    void testCampaignBlockedIfCandidacyPending() {
        authenticateAs(otherUser);

        BusinessException ex = assertThrows(BusinessException.class, () ->
                campaignService.publishContent(
                        pendingCandidacy.getId(),
                        "Campagne prematuree",
                        "Texte",
                        null,
                        "TEXT"
                ));
        assertNotNull(ex.getMessage());
        assertTrue(ex.getMessage().contains("officiellement") || ex.getMessage().contains("valid"));
    }

    @Test
    @DisplayName("Test 30 : Verification publique d'un recepisse de vote cryptographique (SHA-256)")
    void testReceiptVerification() {
        // Empreinte invalide (pas 64 hex)
        ReceiptVerificationDto invalidFormat = votingService.verifyReceipt("trop_court");
        assertFalse(invalidFormat.isValide());
        assertTrue(invalidFormat.getMessage().contains("Format d'empreinte invalide"));

        // Empreinte 64 hex inexistante dans l'urne
        String nonExistentHash = "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";
        ReceiptVerificationDto notFound = votingService.verifyReceipt(nonExistentHash);
        assertFalse(notFound.isValide());
        assertTrue(notFound.getMessage().contains("Aucun bulletin correspondant"));
    }
}

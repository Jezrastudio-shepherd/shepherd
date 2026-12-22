from runs.models import GenesisCopyConfigModel
TestingConfig = GenesisCopyConfigModel(
    defaults=True,
    overwrite=True,
    pretend=False,
    quiet=False,
    unsafe=True,
    vcs_ref="HEAD",
    copier_data_dict={},
    destination_path="/home/kutologo/Jezrastudio-projects/Shepherd/TestDestination",
    source_path="/home/kutologo/PycharmProjects/CopierTestingSite/django"
)

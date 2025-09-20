import {
    Create,
    SimpleForm,
    TextInput,
    // List,
    // DataTable
    Edit,
    TextField,
    DataTable,
    List
} from "react-admin";

export const PersonCreate = () => (
  <Create>
    <SimpleForm>
      <TextInput source="User" />
      <TextInput source="Email"/>
      <TextInput source="Password"/>
    </SimpleForm>
  </Create>
);

export const PersonEdit = () => (
    <Edit>
        <SimpleForm>
            <TextField source="id" />
            <TextInput source="User" />
            <TextInput source="Email" />
            <TextInput source="OldPassword" />
            <TextInput source="NewPassword" />
        </SimpleForm>
    </Edit>
);

export const PersonList = () => (
    <List>
        <DataTable>
            <DataTable.Col source="Email" />
            <DataTable.Col source="User" />
            <DataTable.Col source="id" />
        </DataTable>
    </List>
);